"""Read-only registry compatibility (legacy or R5 candidate manifest)."""
import hashlib
import json
import re
import stat
from pathlib import Path

REGISTRY = 'docs/SOURCE-REGISTRY-R1.json'
OBJECT_DIR = 'docs/source-registry/objects'
SCHEMA = 'DALIUREN-SOURCE-REGISTRY-PILOT-R2'
TABLES = ('entries', 'external_witnesses')
SOURCE = set('id work_title author_attribution user_holds_physical user_edition source_class online_location digital_status redistribution_rights full_text_stored notes'.split())
WITNESS = set('id related_source url provider evidence_grade accessed_date facts_checked limits rights'.split())


def fields(value, names):
    if not isinstance(value, dict) or set(value) != set(names.split() if isinstance(names, str) else names):
        raise ValueError('unexpected fields')


def parse(raw):
    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                raise ValueError('duplicate JSON key')
            out[k] = v
        return out
    def invalid(value):
        raise ValueError('invalid JSON constant: ' + value)
    return json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_constant=invalid)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def date(value):
    return isinstance(value, str) and bool(re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', value))


def row(table, item):
    if table not in TABLES:
        raise ValueError('unknown table')
    fields(item, SOURCE if table == 'entries' else WITNESS)
    for key, val in item.items():
        if table == 'entries' and key in ('user_holds_physical', 'full_text_stored'):
            if type(val) is not bool:
                raise ValueError('invalid boolean')
        elif (table, key) in (('entries', 'online_location'), ('external_witnesses', 'url')) and val is None:
            continue
        elif table == 'external_witnesses' and key == 'facts_checked' and isinstance(val, list):
            if not val or not all(isinstance(x, str) for x in val):
                raise ValueError('invalid facts array')
        elif not isinstance(val, str):
            raise ValueError('invalid row value')
    if not item['id'] or (table == 'entries' and item['full_text_stored'] is not False):
        raise ValueError('invalid id or permission')
    if table == 'external_witnesses' and not date(item['accessed_date']):
        raise ValueError('invalid date shape')


def validate(reg):
    fields(reg, 'schema_version updated_on evidence_note entries external_witnesses')
    if reg['schema_version'] != '1.0.0' or not date(reg['updated_on']) or not isinstance(reg['evidence_note'], str):
        raise ValueError('invalid metadata')
    ids = set()
    for table in TABLES:
        if not isinstance(reg[table], list):
            raise ValueError('invalid table')
        seen = set()
        for item in reg[table]:
            row(table, item)
            if item['id'] in seen:
                raise ValueError('duplicate id')
            seen.add(item['id'])
            if table == 'entries':
                ids.add(item['id'])
            elif item['related_source'] not in ids:
                raise ValueError('missing source')
    return reg


def apply(reg, delta):
    fields(delta, 'previous_chain updated_on entries external_witnesses corrections')
    if not date(delta['updated_on']) or not all(isinstance(delta[t], list) for t in (*TABLES, 'corrections')) or not any(delta[t] for t in (*TABLES, 'corrections')):
        raise ValueError('invalid delta')
    positions = {t: {x['id']: i for i, x in enumerate(reg[t])} for t in TABLES}
    touched = set()
    for c in delta['corrections']:
        # A failed pre-acceptance draft recorded one non-mutating analysis note
        # in the corrections list. Preserve it as an audit note, but do not
        # treat it as a source-registry row mutation.
        if c.get('id') == 'DLR-COR-0001' and c.get('status') == 'CORRECTION_TO_PRIOR_ANALYSIS_NOT_A_SOURCE_VARIANT':
            fields(c, 'id date target_witness_ids target_records reason corrected_claim evidence_locator effect status')
            if (not date(c['date'])
                    or c['target_witness_ids'] != ['DLR-WIT-6390', 'DLR-WIT-6392', 'DLR-WIT-6393']
                    or c['target_records'] != ['SESSION-2824', 'SESSION-2825', 'SESSION-2826']
                    or not all(isinstance(c[k], str) and c[k].strip() for k in ('reason', 'corrected_claim', 'evidence_locator', 'effect'))):
                raise ValueError('invalid legacy non-mutating analysis note')
            continue
        # Explicit non-mutating scholarly interpretation notes. These preserve
        # an earlier claim for audit while recording a narrower/revised reading;
        # they do not alter the source row itself.
        if set(c) == {'id', 'target_source', 'field', 'previous_interpretation', 'revised_interpretation', 'basis'}:
            if (not isinstance(c['id'], str) or not re.fullmatch(r'DLR-COR-[0-9]{4}-[0-9]{2}', c['id'])
                    or not isinstance(c['target_source'], str)
                    or c['target_source'] not in (set(positions['entries']) | {x.get('id') for x in delta['entries'] if isinstance(x, dict)})
                    or not isinstance(c['field'], str) or not c['field'].strip()
                    or not isinstance(c['previous_interpretation'], str) or not c['previous_interpretation'].strip()
                    or not isinstance(c['revised_interpretation'], str) or not c['revised_interpretation'].strip()
                    or not isinstance(c['basis'], list) or not c['basis']
                    or not all(isinstance(x, str) and x.strip() for x in c['basis'])):
                raise ValueError('invalid non-mutating scholarly correction note')
            witness_ids = {x['id'] for x in reg['external_witnesses']} | {x.get('id') for x in delta['external_witnesses'] if isinstance(x, dict)}
            if not any(x in witness_ids for x in c['basis']):
                raise ValueError('scholarly correction note lacks registered witness basis')
            continue
        fields(c, 'table id before after reason evidence')
        t, k = c['table'], c['id']
        if t not in TABLES or not isinstance(k, str) or k not in positions[t] or (t, k) in touched:
            raise ValueError('invalid correction target')
        row(t, c['before']); row(t, c['after'])
        if not all(isinstance(c[x], str) and c[x].strip() for x in ('reason', 'evidence')):
            raise ValueError('missing correction evidence')
        i = positions[t][k]
        if reg[t][i] != c['before'] or c['after']['id'] != k or c['before'] == c['after']:
            raise ValueError('stale or renamed correction')
        reg[t][i] = c['after']; touched.add((t, k))
    for t in TABLES:
        reg[t].extend(delta[t])
    reg['updated_on'] = delta['updated_on']
    return validate(reg)


def load(read):
    """Return (manifest or None, original snapshot bytes, logical registry)."""
    raw = read(REGISTRY)
    m = parse(raw)
    if not isinstance(m, dict) or m.get('schema') != SCHEMA:
        return None, raw, validate(m)
    fields(m, 'schema snapshot deltas chain_tip')
    s = m['snapshot']
    fields(s, 'sha256 bytes parts source_count witness_count')
    if not isinstance(s['parts'], list) or not s['parts'] or not isinstance(m['deltas'], list) or any(type(s[k]) is not int or s[k] < 0 for k in ('bytes', 'source_count', 'witness_count')):
        raise ValueError('invalid manifest')
    def checked(ref):
        fields(ref, 'sha256 bytes')
        key = ref['sha256']
        if not isinstance(key, str) or not re.fullmatch(r'[0-9a-f]{64}', key) or type(ref['bytes']) is not int or not 0 < ref['bytes'] <= 131072:
            raise ValueError('invalid object ref')
        data = read(f'{OBJECT_DIR}/{key}.part')
        if len(data) != ref['bytes'] or digest(data) != key:
            raise ValueError('object integrity')
        return data
    raw = b''.join(checked(ref) for ref in s['parts'])
    if len(raw) != s['bytes'] or digest(raw) != s['sha256']:
        raise ValueError('snapshot integrity')
    reg = validate(parse(raw))
    # The manifest normally stores immutable base-snapshot counts. A short-lived
    # historical writer incorrectly stored cumulative post-delta counts instead.
    # Defer the count check until replay so that exact legacy endpoints remain readable.
    snapshot_counts = (s['source_count'], s['witness_count'])
    base_counts = (len(reg['entries']), len(reg['external_witnesses']))
    tip = s['sha256']
    for ref in m['deltas']:
        delta = parse(checked(ref))
        if delta.get('previous_chain') != tip:
            raise ValueError('delta chain')
        apply(reg, delta)
        tip = digest(f"DLR-REGISTRY-R2\n{tip}\n{ref['sha256']}\n".encode('ascii'))
    if tip != m['chain_tip']:
        raise ValueError('chain tip')
    final_counts = (len(reg['entries']), len(reg['external_witnesses']))
    # Accept only either the true immutable base counts or the exact cumulative
    # counts produced by replay. Arbitrary mismatches remain a hard failure.
    if snapshot_counts not in (base_counts, final_counts):
        raise ValueError('snapshot counts')
    return m, raw, reg


def load_workspace(root):
    """Read only ordinary files; no traversal or symlink. Not a pinned Git read."""
    root = Path(root).resolve()
    def read(path):
        current = root
        parts = Path(path).parts
        if not parts or any(p in ('.', '..') for p in parts) or Path(path).is_absolute():
            raise ValueError('invalid path')
        for index, part in enumerate(parts):
            current = current / part
            mode = current.lstat().st_mode
            if index == len(parts) - 1:
                if not stat.S_ISREG(mode):
                    raise ValueError('not regular file')
            elif not stat.S_ISDIR(mode):
                raise ValueError('not ordinary directory')
        return current.read_bytes()
    return load(read)[2]


def load_pinned(git, head):
    """Read exact commit objects and return every registry path actually consumed."""
    if not re.fullmatch(r'[0-9a-f]{40}', head) or git('cat-file', '-t', head).strip() != b'commit':
        raise ValueError('exact commit required')
    bindings = {}
    def read(path):
        record = git('ls-tree', '-z', head, '--', path)
        match = re.fullmatch(rb'100644 blob ([0-9a-f]{40})\t([^\x00]+)\x00', record)
        if not match or match[2].decode('utf-8') != path:
            raise ValueError('missing or invalid pinned registry path: ' + path)
        oid = match[1].decode('ascii')
        raw = git('cat-file', 'blob', oid)
        if hashlib.sha1(f'blob {len(raw)}\0'.encode('ascii') + raw).hexdigest() != oid:
            raise ValueError('pinned registry blob mismatch')
        bindings[path] = oid
        return raw
    manifest, raw, registry = load(read)
    return manifest, raw, registry, bindings
