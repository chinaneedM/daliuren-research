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


def transition(repo, old_head, new_head):
    git = git_reader(repo)
    old, old_raw, old_reg, old_bind = load_pinned(git, old_head)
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
    return dict(schema='DALIUREN-REGISTRY-TRANSITION-R1', old_head=old_head, head=new_head,
                tree=git('rev-parse', new_head+'^{tree}').decode().strip(),
                kind=kind, appended_deltas=added, source_count=len(new_reg['entries']),
                witness_count=len(new_reg['external_witnesses']), result='PASS', scope='ENDPOINTS_ONLY')


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--repo', default='.'); p.add_argument('--head', required=True); p.add_argument('--old-head')
    args = p.parse_args()
    result = transition(args.repo, args.old_head, args.head) if args.old_head else audit(args.repo, args.head)
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
