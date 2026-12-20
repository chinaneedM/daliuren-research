"""Read-only legacy registry audit; never writes or migrates repository files."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

REGISTRY = 'docs/SOURCE-REGISTRY-R1.json'
LIMIT = 131072
FIELDS = {'schema_version', 'updated_on', 'evidence_note', 'entries', 'external_witnesses'}

NODE = r'''
const {execFileSync} = require('node:child_process');
const {createHash} = require('node:crypto');
const {TextDecoder} = require('node:util');
const [repo, head, path] = process.argv.slice(1);
const git = (...a) => execFileSync('git', ['--no-replace-objects','-C',repo,...a], {maxBuffer: 64*1024*1024});
const hash = (b, a='sha256') => createHash(a).update(b).digest('hex');
if (!/^[0-9a-f]{40}$/.test(head) || git('cat-file','-t',head).toString().trim() !== 'commit') throw Error('invalid commit');
const row = git('ls-tree','-z',head,'--',path).toString('utf8');
const m = /^100644 blob ([0-9a-f]{40})\t([^\0]+)\0$/.exec(row);
if (!m || m[2] !== path) throw Error('invalid registry tree entry');
const raw = git('cat-file','blob',m[1]);
if (hash(Buffer.concat([Buffer.from("blob "+raw.length+"\0"),raw]),'sha1') !== m[1]) throw Error('blob mismatch');
const parts=[]; let start=0, end=0;
while(end<raw.length){let n=raw.indexOf(10,end); n=n<0?raw.length:n+1; if(n-end>131072)throw Error('oversized line'); if(n-start>131072){parts.push(raw.subarray(start,end));start=end;}end=n;}
if(end>start)parts.push(raw.subarray(start,end));
const refs=parts.map(p=>({sha256:hash(p),bytes:p.length}));
const objects=new Map(refs.map((r,i)=>[r.sha256,parts[i]]));
const recovered=Buffer.concat(refs.map(r=>{const p=objects.get(r.sha256);if(p.length!==r.bytes||hash(p)!==r.sha256)throw Error('part mismatch');return p;}));
if(!raw.equals(recovered))throw Error('snapshot mismatch');
const registry=JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(recovered));
const keys=Object.keys(registry).sort().join(',');
if(keys!=='entries,evidence_note,external_witnesses,schema_version,updated_on'||registry.schema_version!=='1.0.0'||!Array.isArray(registry.entries)||!Array.isArray(registry.external_witnesses))throw Error('invalid legacy shape');
const s=new Set(),w=new Set();
for(const x of registry.entries){if(typeof x.id!=='string'||!x.id||s.has(x.id)||x.full_text_stored!==false)throw Error('invalid source');s.add(x.id);}
for(const x of registry.external_witnesses){if(typeof x.id!=='string'||!x.id||w.has(x.id)||!s.has(x.related_source))throw Error('invalid witness');w.add(x.id);}
process.stdout.write(JSON.stringify({blob:m[1],snapshot_sha256:hash(raw),bytes:raw.length,parts:refs,registry}));
'''


def strict_json(raw):
    def pairs(items):
        out = {}
        for key, value in items:
            if key in out:
                raise ValueError('duplicate JSON key')
            out[key] = value
        return out
    def invalid(value):
        raise ValueError('invalid JSON constant: ' + value)
    return json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_constant=invalid)


def audit(repo, head):
    repo = str(Path(repo).resolve())
    def git(*args):
        return subprocess.check_output(['git', '--no-replace-objects', '-C', repo, *args])
    if not re.fullmatch('[0-9a-f]{40}', head) or git('cat-file', '-t', head).strip() != b'commit':
        raise ValueError('invalid commit')
    match = re.fullmatch(rb'100644 blob ([0-9a-f]{40})\t([^\x00]+)\x00', git('ls-tree', '-z', head, '--', REGISTRY))
    if not match or match[2].decode() != REGISTRY:
        raise ValueError('invalid registry tree entry')
    blob = match[1].decode()
    raw = git('cat-file', 'blob', blob)
    if hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() != blob:
        raise ValueError('blob mismatch')
    parts, current = [], bytearray()
    lines = raw.split(b'\n')
    for i, line in enumerate(lines):
        line += b'\n' if i < len(lines) - 1 else b''
        if len(line) > LIMIT:
            raise ValueError('oversized line')
        if len(current) + len(line) > LIMIT:
            parts.append(bytes(current)); current.clear()
        current.extend(line)
    if current:
        parts.append(bytes(current))
    digest = lambda data: hashlib.sha256(data).hexdigest()
    refs = [{'sha256': digest(p), 'bytes': len(p)} for p in parts]
    objects = dict(zip((r['sha256'] for r in refs), parts))
    restored = []
    for ref in refs:
        p = objects[ref['sha256']]
        if len(p) != ref['bytes'] or digest(p) != ref['sha256']:
            raise ValueError('part mismatch')
        restored.append(p)
    recovered = b''.join(restored)
    if recovered != raw:
        raise ValueError('snapshot mismatch')
    registry = strict_json(recovered)
    if set(registry) != FIELDS or registry['schema_version'] != '1.0.0' or not all(isinstance(registry[t], list) for t in ('entries', 'external_witnesses')):
        raise ValueError('invalid legacy shape')
    sources, witnesses = set(), set()
    for row in registry['entries']:
        key = row['id']
        if not isinstance(key, str) or not key or key in sources or row['full_text_stored'] is not False:
            raise ValueError('invalid source')
        sources.add(key)
    for row in registry['external_witnesses']:
        key = row['id']
        if not isinstance(key, str) or not key or key in witnesses or row['related_source'] not in sources:
            raise ValueError('invalid witness')
        witnesses.add(key)
    expected = dict(blob=blob, snapshot_sha256=digest(raw), bytes=len(raw), parts=refs, registry=registry)
    other = strict_json(subprocess.check_output(['node', '-e', NODE, repo, head, REGISTRY]))
    if expected != other:
        raise ValueError('independent runtime disagreement')
    return dict(schema='DALIUREN-REGISTRY-LEGACY-REPLAY-R1', head=head, tree=git('rev-parse', head+'^{tree}').decode().strip(), blob=blob, snapshot_sha256=digest(raw), bytes=len(raw), part_count=len(parts), max_part_bytes=max(map(len,parts)), source_count=len(sources), witness_count=len(witnesses), result='PASS', scope='LEGACY_READ_ONLY_DUAL_RUNTIME')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--head', required=True)
    parser.add_argument('--repo', default='.')
    args = parser.parse_args()
    print(json.dumps(audit(args.repo, args.head), ensure_ascii=False, separators=(',', ':')))
