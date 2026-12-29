"""Bounded fixed-commit inventory of source registry consumers; read-only."""
import argparse
import json
import re
import subprocess
from pathlib import Path

SELF = 'scripts/registry_consumer_audit.py'
EXTENSIONS = {'.py', '.mjs', '.js', '.yaml', '.yml', '.ps1', '.sh'}
ROOTS = ('scripts/', 'tests/', '.github/workflows/', 'daliuren/', 'study/')
PATTERN = re.compile(r'SOURCE-REGISTRY|external_witnesses|source_registry|registry_legacy|registry_path|registry_transition', re.I)
KNOWN = {
    '.github/workflows/verify-foundation.yml': 'CI',
    'scripts/registry_legacy_replay.py': 'dual-runtime legacy audit',
    'scripts/verify_project_state.py': 'workspace and pinned recovery',
    'scripts/verify_recovery_receipts_r3.mjs': 'independent pinned bindings',
    'tests/test_m05_closure.py': 'historical source ID validation',
    'scripts/registry_compat.py': 'workspace compatibility and content replay',
    'tests/test_registry_compat.py': 'compatibility fixtures',
    'scripts/registry_pinned_replay.mjs': 'independent pinned replay',
    'tests/test_registry_pinned.py': 'pinned dual-runtime fixtures',
    'scripts/registry_transition.py': 'compatible dual-runtime replay and endpoint transition',
    'tests/test_registry_transition.py': 'transition fixtures',
    'study/research/registry-target-2911-r1.py': 'read-only exact-HEAD targeted witness and source binding audit; bounded receipt',
    'tests/test_zhizhi_single_97_audit_2821.py': '97-case parity audit and source registry integrity',
}


def audit(repo, head):
    def git(*args):
        return subprocess.check_output(['git', '--no-replace-objects', '-C', str(repo), *args])
    if not re.fullmatch(r'[0-9a-f]{40}', head) or git('cat-file', '-t', head).strip() != b'commit':
        raise ValueError('exact commit required')
    tree = git('rev-parse', head + '^{tree}').decode().strip()
    candidates = {}
    for record in git('ls-tree', '-rz', tree).split(b'\0'):
        if not record:
            continue
        meta, name = record.split(b'\t', 1)
        mode, kind, oid = meta.decode('ascii').split()
        path = name.decode('utf-8')
        if path == SELF or not path.startswith(ROOTS) or Path(path).suffix.lower() not in EXTENSIONS:
            continue
        if mode not in ('100644', '100755') or kind != 'blob':
            raise ValueError('unexpected code object: ' + path)
        candidates[path] = oid
    hits = []
    for path, oid in sorted(candidates.items()):
        raw = git('cat-file', 'blob', oid).decode('utf-8')
        if PATTERN.search(raw):
            hits.append(path)
    unknown = sorted(set(hits) - KNOWN.keys())
    missing = sorted(KNOWN.keys() - set(hits))
    return {'schema': 'DALIUREN-REGISTRY-CONSUMER-AUDIT-R1', 'head': head, 'tree': tree,
            'files_checked': len(candidates), 'direct_consumer_count': len(hits),
            'unknown_count': len(unknown), 'missing_count': len(missing),
            'unknown_preview': unknown[:5], 'missing_preview': missing[:5],
            'result': 'PASS' if not unknown and not missing else 'REVIEW_REQUIRED',
            'scope': 'KEYWORD_STATIC_CODE_ONLY'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', default='.')
    parser.add_argument('--head', required=True)
    args = parser.parse_args()
    result = audit(args.repo, args.head)
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    if result['result'] != 'PASS':
        raise SystemExit(1)
