"""Read-only source registry transition gate; checks the two pinned endpoints."""
import argparse
import json
import subprocess
from pathlib import Path

if __package__:
    from .registry_compat import REGISTRY, OBJECT_DIR, TABLES, digest, load_pinned, parse
    from .registry_legacy_replay import audit as legacy_audit
else:
    from registry_compat import REGISTRY, OBJECT_DIR, TABLES, digest, load_pinned, parse
    from registry_legacy_replay import audit as legacy_audit

NODE = r'''
const {loadPinned}=await import(process.argv[1]);
const {execFileSync}=await import('node:child_process');
const {createHash}=await import('node:crypto');
const [repo,head]=process.argv.slice(2), bindings={};
const git=(...a)=>execFileSync('git',['--no-replace-objects','-C',repo,...a],{maxBuffer:64*1024*1024});
if(!/^[0-9a-f]{40}$/.test(head)||git('cat-file','-t',head).toString().trim()!=='commit')throw Error('invalid commit');
const out=loadPinned(path=>{
 const m=/^100644 blob ([0-9a-f]{40})\t([^\0]+)\0$/.exec(git('ls-tree','-z',head,'--',path).toString('utf8'));
 if(!m||m[2]!==path)throw Error('invalid path');
 const b=git('cat-file','blob',m[1]);
 if(createHash('sha1').update(Buffer.from('blob '+b.length+'\0')).update(b).digest('hex')!==m[1])throw Error('blob mismatch');
 bindings[path]=m[1];return b;
});
console.log(JSON.stringify({registry:out.registry,bindings,sha256:createHash('sha256').update(out.raw).digest('hex'),tip:out.tip}));
'''


def git_reader(repo):
    repo = str(Path(repo).resolve())
    return lambda *a: subprocess.check_output(['git', '--no-replace-objects', '-C', repo, *a])


def audit(repo, head):
    git = git_reader(repo)
    m, raw, registry, bindings = load_pinned(git, head)
    if m is None:
        return legacy_audit(str(Path(repo).resolve()), head)
    module = Path(__file__).resolve().with_name('registry_pinned_replay.mjs').as_uri()
    node = parse(subprocess.check_output(['node', '--input-type=module', '-e', NODE, module, str(Path(repo).resolve()), head]))
    if node != dict(registry=registry, bindings=bindings, sha256=digest(raw), tip=m['chain_tip']):
        raise ValueError('independent runtime disagreement')
    return dict(schema='DALIUREN-REGISTRY-COMPAT-REPLAY-R1', head=head,
                tree=git('rev-parse', head+'^{tree}').decode().strip(),
                snapshot_sha256=digest(raw), bytes=len(raw),
                part_count=len(m['snapshot']['parts']), delta_count=len(m['deltas']),
                source_count=len(registry['entries']), witness_count=len(registry['external_witnesses']),
                bindings_count=len(bindings), chain_tip=m['chain_tip'], result='PASS', scope='PINNED_DUAL_RUNTIME')


REPAIR_PROOF = 'docs/source-registry/repairs/terminal-delta-chain-repair-001.json'
TAIL_REPAIR_PROOF = 'docs/source-registry/repairs/tail-chain-repair-002.json'


def _git_blob(git, head, path):
    import hashlib
    record = git('ls-tree', '-z', head, '--', path)
    import re
    match = re.fullmatch(rb'100644 blob ([0-9a-f]{40})\t([^\x00]+)\x00', record)
    if not match or match[2].decode('utf-8') != path:
        raise ValueError('repair proof/object path missing or invalid')
    oid = match[1].decode('ascii')
    raw = git('cat-file', 'blob', oid)
    if hashlib.sha1(f'blob {len(raw)}\0'.encode('ascii') + raw).hexdigest() != oid:
        raise ValueError('repair proof/object Git blob mismatch')
    return oid, raw


def _terminal_repair(repo, git, old_head, new_head, old_error):
    import hashlib
    import re
    if str(old_error) != 'delta chain':
        raise old_error
    _, proof_raw = _git_blob(git, new_head, REPAIR_PROOF)
    proof = parse(proof_raw)
    required = {
        'schema', 'anchor_head', 'broken_head', 'broken_manifest_blob', 'broken_manifest_chain_tip',
        'anchor_chain_tip', 'prefix_delta_count', 'total_delta_count',
        'penultimate_delta_sha256', 'penultimate_expected_chain_tip',
        'old_terminal_sha256', 'old_terminal_bytes', 'old_terminal_previous_chain',
        'old_terminal_replayed_tip', 'new_terminal_sha256', 'new_terminal_bytes',
        'new_terminal_previous_chain', 'new_chain_tip', 'introduced_by',
        'downstream_append_by'
    }
    if not isinstance(proof, dict) or set(proof) != required or proof['schema'] != 'DALIUREN-REGISTRY-TERMINAL-REPAIR-R1':
        raise ValueError('invalid terminal repair proof')
    for ancestor in (proof['anchor_head'], proof['broken_head'], old_head):
        git('merge-base', '--is-ancestor', ancestor, new_head)
    for key in ('anchor_head', 'broken_head', 'introduced_by', 'downstream_append_by'):
        if not isinstance(proof[key], str) or not re.fullmatch(r'[0-9a-f]{40}', proof[key]):
            raise ValueError('invalid repair proof commit')
    git('merge-base', '--is-ancestor', proof['anchor_head'], proof['introduced_by'])
    git('merge-base', '--is-ancestor', proof['introduced_by'], proof['downstream_append_by'])
    git('merge-base', '--is-ancestor', proof['downstream_append_by'], proof['broken_head'])
    git('merge-base', '--is-ancestor', proof['anchor_head'], proof['broken_head'])
    git('merge-base', '--is-ancestor', proof['broken_head'], old_head)
    introduced_blob, introduced_raw = _git_blob(git, proof['introduced_by'], REGISTRY)
    introduced_manifest = parse(introduced_raw)
    if (len(introduced_manifest.get('deltas', [])) != proof['prefix_delta_count']
            or introduced_manifest.get('chain_tip') != proof['old_terminal_previous_chain']):
        raise ValueError('introduced-by manifest does not match proof')
    downstream_blob, downstream_raw = _git_blob(git, proof['downstream_append_by'], REGISTRY)
    downstream_manifest = parse(downstream_raw)
    if (len(downstream_manifest.get('deltas', [])) != proof['total_delta_count']
            or downstream_manifest.get('chain_tip') != proof['broken_manifest_chain_tip']):
        raise ValueError('downstream-append manifest does not match proof')
    old_manifest_blob, old_manifest_raw = _git_blob(git, proof['broken_head'], REGISTRY)
    if old_manifest_blob != proof['broken_manifest_blob']:
        raise ValueError('broken manifest blob does not match proof')
    old_manifest = parse(old_manifest_raw)
    new_manifest, new_raw, new_reg, new_bind = load_pinned(git, new_head)
    anchor_manifest, anchor_raw, anchor_reg, anchor_bind = load_pinned(git, proof['anchor_head'])
    if old_manifest.get('schema') != 'DALIUREN-SOURCE-REGISTRY-PILOT-R2' or not isinstance(old_manifest.get('deltas'), list):
        raise ValueError('broken endpoint is not the expected R2 manifest')
    if old_manifest.get('chain_tip') != proof['broken_manifest_chain_tip'] or new_manifest.get('chain_tip') != proof['new_chain_tip']:
        raise ValueError('manifest chain tip differs from repair proof')
    if old_manifest.get('snapshot') != new_manifest.get('snapshot') or old_manifest.get('snapshot') != anchor_manifest.get('snapshot'):
        raise ValueError('repair changed immutable snapshot')
    old_deltas, new_deltas = old_manifest['deltas'], new_manifest['deltas']
    prefix = proof['prefix_delta_count']
    total = proof['total_delta_count']
    if type(prefix) is not int or type(total) is not int or prefix < 1 or total != prefix + 1:
        raise ValueError('invalid repair range')
    if len(old_deltas) != total or len(new_deltas) != total or len(anchor_manifest['deltas']) != prefix - 1:
        raise ValueError('unexpected delta counts')
    if old_deltas[:-1] != new_deltas[:-1] or new_deltas[:prefix - 1] != anchor_manifest['deltas']:
        raise ValueError('repair changed prior delta references')
    if old_deltas[-1] != {'sha256': proof['old_terminal_sha256'], 'bytes': proof['old_terminal_bytes']}:
        raise ValueError('old terminal reference differs from proof')
    if new_deltas[-1] != {'sha256': proof['new_terminal_sha256'], 'bytes': proof['new_terminal_bytes']}:
        raise ValueError('new terminal reference differs from proof')
    if anchor_manifest['chain_tip'] != proof['anchor_chain_tip']:
        raise ValueError('anchor chain tip differs from proof')
    def object_at(head, ref):
        oid, raw = _git_blob(git, head, f'{OBJECT_DIR}/{ref["sha256"]}.part')
        if len(raw) != ref['bytes'] or digest(raw) != ref['sha256']:
            raise ValueError('terminal object content address mismatch')
        return parse(raw)
    penultimate_ref = new_deltas[prefix - 1]
    penultimate = object_at(new_head, penultimate_ref)
    if penultimate.get('previous_chain') != proof['anchor_chain_tip']:
        raise ValueError('penultimate delta does not extend valid anchor')
    penultimate_tip = digest(f"DLR-REGISTRY-R2\n{proof['anchor_chain_tip']}\n{penultimate_ref['sha256']}\n".encode('ascii'))
    if penultimate_ref['sha256'] != proof['penultimate_delta_sha256'] or penultimate_tip != proof['penultimate_expected_chain_tip']:
        raise ValueError('penultimate chain recomputation differs from proof')
    old_ref, new_ref = old_deltas[-1], new_deltas[-1]
    old_terminal = object_at(old_head, old_ref)
    preserved_old_terminal = object_at(new_head, old_ref)
    if preserved_old_terminal != old_terminal:
        raise ValueError('original terminal delta object was not preserved at new endpoint')
    new_terminal = object_at(new_head, new_ref)
    if old_terminal.get('previous_chain') != proof['old_terminal_previous_chain']:
        raise ValueError('old terminal previous_chain differs from proof')
    if old_terminal['previous_chain'] == penultimate_tip:
        raise ValueError('old terminal delta does not contain the recorded chain break')
    if new_terminal.get('previous_chain') != proof['new_terminal_previous_chain'] or new_terminal['previous_chain'] != penultimate_tip:
        raise ValueError('corrected terminal previous_chain is not derived from prefix')
    old_copy, new_copy = dict(old_terminal), dict(new_terminal)
    old_copy.pop('previous_chain', None); new_copy.pop('previous_chain', None)
    if old_copy != new_copy:
        raise ValueError('repair changed terminal delta payload beyond previous_chain')
    old_replayed_tip = digest(f"DLR-REGISTRY-R2\n{old_terminal['previous_chain']}\n{old_ref['sha256']}\n".encode('ascii'))
    new_tip = digest(f"DLR-REGISTRY-R2\n{new_terminal['previous_chain']}\n{new_ref['sha256']}\n".encode('ascii'))
    if old_replayed_tip != proof['old_terminal_replayed_tip'] or old_replayed_tip == proof['broken_manifest_chain_tip']:
        raise ValueError('old terminal mismatch evidence differs')
    if new_tip != proof['new_chain_tip']:
        raise ValueError('corrected chain tip does not recompute')
    return dict(schema='DALIUREN-REGISTRY-TRANSITION-R1', old_head=old_head, broken_head=proof['broken_head'], head=new_head,
                tree=git('rev-parse', new_head+'^{tree}').decode().strip(),
                kind='REPAIRED_TERMINAL_DELTA_CHAIN', appended_deltas=0,
                source_count=len(new_reg['entries']), witness_count=len(new_reg['external_witnesses']),
                result='PASS', scope='EXPLICIT_SINGLE_FIELD_TERMINAL_REPAIR',
                proof_path=REPAIR_PROOF, proof_blob=_git_blob(git, new_head, REPAIR_PROOF)[0],
                preserved_prior_deltas=prefix, corrected_terminal_delta=new_ref['sha256'],
                original_terminal_preserved=True, original_terminal_delta=old_ref['sha256'])


def _tail_repair(repo, git, base_head, new_head, old_error):
    """Verify a bounded, content-addressed delta-tail repair without rewriting history."""
    import re
    if str(old_error) not in ('delta chain', 'object integrity', 'chain tip'):
        raise old_error
    _, proof_raw = _git_blob(git, new_head, TAIL_REPAIR_PROOF)
    proof = parse(proof_raw)
    required = {
        'schema', 'old_head', 'broken_head', 'old_manifest_blob', 'old_chain_tip',
        'prefix_delta_count', 'prefix_chain_tip', 'old_tail', 'new_tail', 'new_chain_tip'
    }
    if not isinstance(proof, dict) or set(proof) != required or proof['schema'] != 'DALIUREN-REGISTRY-TAIL-REPAIR-R2':
        raise ValueError('invalid tail repair proof')
    for key in ('old_head', 'broken_head'):
        if not isinstance(proof[key], str) or not re.fullmatch(r'[0-9a-f]{40}', proof[key]):
            raise ValueError('invalid tail repair commit')
    git('merge-base', '--is-ancestor', proof['old_head'], base_head)
    git('merge-base', '--is-ancestor', base_head, new_head)
    git('merge-base', '--is-ancestor', proof['broken_head'], proof['old_head'])
    old_manifest_blob, old_raw = _git_blob(git, proof['old_head'], REGISTRY)
    if old_manifest_blob != proof['old_manifest_blob']:
        raise ValueError('old manifest blob differs from tail repair proof')
    old_manifest = parse(old_raw)
    new_manifest, new_raw, new_reg, new_bind = load_pinned(git, new_head)
    if old_manifest.get('schema') != 'DALIUREN-SOURCE-REGISTRY-PILOT-R2':
        raise ValueError('old endpoint is not source registry R2')
    if old_manifest.get('chain_tip') != proof['old_chain_tip']:
        raise ValueError('old chain tip differs from proof')
    if old_manifest.get('snapshot') != new_manifest.get('snapshot'):
        raise ValueError('tail repair changed immutable snapshot')
    old_deltas, new_deltas = old_manifest['deltas'], new_manifest['deltas']
    prefix = proof['prefix_delta_count']
    if type(prefix) is not int or prefix < 1 or len(old_deltas) != len(new_deltas):
        raise ValueError('invalid tail repair prefix')
    if old_deltas[:prefix] != new_deltas[:prefix]:
        raise ValueError('tail repair changed prefix delta references')
    if old_deltas[prefix:] != proof['old_tail'] or new_deltas[prefix:] != proof['new_tail']:
        raise ValueError('tail references differ from proof')
    if (not isinstance(proof['old_tail'], list) or not isinstance(proof['new_tail'], list)
            or len(proof['old_tail']) != len(proof['new_tail'])
            or prefix + len(proof['new_tail']) != len(new_deltas)):
        raise ValueError('invalid tail reference lists')

    def raw_object(head, ref):
        oid, raw = _git_blob(git, head, f'{OBJECT_DIR}/{ref["sha256"]}.part')
        if len(raw) != ref['bytes']:
            raise ValueError('tail object byte length differs')
        return oid, raw, parse(raw)

    # Recompute the unchanged prefix from the immutable snapshot.
    tip = old_manifest['snapshot']['sha256']
    for ref in new_deltas[:prefix]:
        _, raw, delta = raw_object(new_head, ref)
        if digest(raw) != ref['sha256'] or delta.get('previous_chain') != tip:
            raise ValueError('unchanged prefix object or chain invalid')
        tip = digest(f"DLR-REGISTRY-R2\\n{tip}\\n{ref['sha256']}\\n".encode('ascii'))
    if tip != proof['prefix_chain_tip']:
        raise ValueError('prefix chain tip differs from proof')

    for old_ref, new_ref in zip(proof['old_tail'], proof['new_tail']):
        old_oid, old_bytes, old_delta = raw_object(proof['old_head'], old_ref)
        preserved_oid, preserved_bytes, _ = raw_object(new_head, old_ref)
        if old_oid != preserved_oid or old_bytes != preserved_bytes:
            raise ValueError('original tail object was not preserved')
        _, new_bytes, new_delta = raw_object(new_head, new_ref)
        if digest(new_bytes) != new_ref['sha256']:
            raise ValueError('repaired tail object content address mismatch')
        if new_delta.get('previous_chain') != tip:
            raise ValueError('repaired tail previous_chain mismatch')
        old_payload, new_payload = dict(old_delta), dict(new_delta)
        old_payload.pop('previous_chain', None)
        new_payload.pop('previous_chain', None)
        if old_payload != new_payload:
            raise ValueError('tail repair changed delta payload beyond previous_chain')
        tip = digest(f"DLR-REGISTRY-R2\\n{tip}\\n{new_ref['sha256']}\\n".encode('ascii'))
    if tip != proof['new_chain_tip'] or new_manifest['chain_tip'] != proof['new_chain_tip']:
        raise ValueError('repaired tail chain tip mismatch')
    return dict(schema='DALIUREN-REGISTRY-TRANSITION-R1', old_head=base_head, broken_head=proof['broken_head'],
                head=new_head, tree=git('rev-parse', new_head+'^{tree}').decode().strip(),
                kind='REPAIRED_DELTA_TAIL', appended_deltas=0,
                source_count=len(new_reg['entries']), witness_count=len(new_reg['external_witnesses']),
                result='PASS', scope='PROOF_GATED_MULTI_DELTA_TAIL_REPAIR',
                proof_path=TAIL_REPAIR_PROOF, proof_blob=_git_blob(git, new_head, TAIL_REPAIR_PROOF)[0],
                preserved_prefix_deltas=prefix, repaired_tail_deltas=len(proof['new_tail']),
                original_tail_objects_preserved=True, new_chain_tip=tip)


def load_workspace_verified(repo):
    """Load a strict registry, or accept only a fully proven historical tail repair."""
    if __package__:
        from .registry_compat import load_workspace
    else:
        from registry_compat import load_workspace
    root = Path(repo).resolve()
    try:
        return load_workspace(root)
    except ValueError as exc:
        if str(exc) not in ('delta chain', 'object integrity', 'chain tip'):
            raise
    git = git_reader(root)
    head = git('rev-parse', 'HEAD').decode().strip()
    try:
        _, tail_raw = _git_blob(git, head, TAIL_REPAIR_PROOF)
    except ValueError:
        tail_raw = None
    if tail_raw is not None:
        proof = parse(tail_raw)
        _tail_repair(root, git, proof['old_head'], head, ValueError('object integrity'))
        return load_pinned(git, head)[2]
    _, proof_raw = _git_blob(git, head, REPAIR_PROOF)
    proof = parse(proof_raw)
    _terminal_repair(root, git, proof['broken_head'], head, ValueError('delta chain'))
    return load_pinned(git, head)[2]


def transition(repo, old_head, new_head):
    git = git_reader(repo)
    try:
        old, old_raw, old_reg, old_bind = load_pinned(git, old_head)
    except ValueError as exc:
        try:
            _, tail_raw = _git_blob(git, new_head, TAIL_REPAIR_PROOF)
        except ValueError:
            tail_raw = None
        if tail_raw is not None:
            return _tail_repair(repo, git, old_head, new_head, exc)
        return _terminal_repair(repo, git, old_head, new_head, exc)
    # Verify the historical repair even when the adjacent base is already repaired.
    try:
        _, tail_raw = _git_blob(git, new_head, TAIL_REPAIR_PROOF)
    except ValueError:
        tail_raw = None
    repair_result = None
    if tail_raw is not None:
        repair_result = _tail_repair(repo, git, old_head, new_head, ValueError('object integrity'))
    else:
        try:
            _, _proof_raw = _git_blob(git, new_head, REPAIR_PROOF)
        except ValueError:
            _proof_raw = None
        if _proof_raw is not None:
            repair_result = _terminal_repair(repo, git, old_head, new_head, ValueError('delta chain'))
    new, new_raw, new_reg, new_bind = load_pinned(git, new_head)
    if old is None and new is None:
        # Legacy corrections were permitted; do not imply their history is journaled.
        for table in TABLES:
            old_ids = [x['id'] for x in old_reg[table]]
            old_set = set(old_ids)
            if [x['id'] for x in new_reg[table] if x['id'] in old_set] != old_ids:
                raise ValueError('legacy record removed or reordered')
        kind = 'LEGACY_UNCHANGED' if old_raw == new_raw else 'LEGACY_CHANGE_UNJOURNALED'
        added = 0
    elif old is None:
        if new_raw != old_raw or new_reg != old_reg or new['deltas']:
            raise ValueError('migration must be byte-exact and delta-free')
        changed = {p.decode('utf-8') for p in git('diff','--no-renames','--name-only','-z',old_head,new_head).split(b'\0') if p}
        if not changed <= set(new_bind) or REGISTRY not in changed:
            raise ValueError('migration must be isolated to registry objects')
        kind, added = 'LOSSLESS_MIGRATION', 0
    elif new is None:
        raise ValueError('registry format rollback')
    else:
        if old_raw != new_raw:
            raise ValueError('immutable snapshot changed')
        if old['snapshot'] != new['snapshot']:
            old_s, new_s = old['snapshot'], new['snapshot']
            old_base = {k: v for k, v in old_s.items() if k not in ('source_count', 'witness_count')}
            new_base = {k: v for k, v in new_s.items() if k not in ('source_count', 'witness_count')}
            # Repair only the known historical writer error: old manifest counts
            # equal its fully replayed logical registry, while the new manifest
            # restores counts to the unchanged immutable snapshot.
            if (old_base != new_base
                    or (old_s['source_count'], old_s['witness_count']) != (len(old_reg['entries']), len(old_reg['external_witnesses']))
                    or (new_s['source_count'], new_s['witness_count']) != (len(parse(new_raw)['entries']), len(parse(new_raw)['external_witnesses']))):
                raise ValueError('immutable snapshot changed')
        if new['deltas'][:len(old['deltas'])] != old['deltas']:
            raise ValueError('delta history removed or replaced')
        if any(new_bind.get(p) != oid for p, oid in old_bind.items() if p != REGISTRY):
            raise ValueError('prior object binding changed')
        added = len(new['deltas']) - len(old['deltas'])
        kind = 'APPEND' if added else 'UNCHANGED'
    result = dict(schema='DALIUREN-REGISTRY-TRANSITION-R1', old_head=old_head, head=new_head,
                  tree=git('rev-parse', new_head+'^{tree}').decode().strip(),
                  kind=kind, appended_deltas=added, source_count=len(new_reg['entries']),
                  witness_count=len(new_reg['external_witnesses']), result='PASS', scope='ENDPOINTS_ONLY')
    if repair_result is not None:
        result['historical_repair'] = repair_result
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--repo', default='.'); p.add_argument('--head', required=True); p.add_argument('--old-head')
    args = p.parse_args()
    result = transition(args.repo, args.old_head, args.head) if args.old_head else audit(args.repo, args.head)
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
