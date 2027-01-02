import json
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from scripts.registry_compat import REGISTRY, OBJECT_DIR, SOURCE, WITNESS, SCHEMA, digest
from scripts.registry_transition import audit, transition, load_workspace_verified, TAIL_REPAIR_PROOF
from scripts import registry_consumer_audit


def enc(x):
    return (json.dumps(x, ensure_ascii=False, indent=2)+'\n').encode()


@unittest.skipUnless(shutil.which('git'), 'git unavailable')
class TransitionTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup); self.root=Path(tmp.name)
        self.git('init','-q');self.git('config','user.name','Fixture');self.git('config','user.email','fixture@example.invalid');self.git('config','core.autocrlf','false')
        s=dict.fromkeys(SOURCE,'');s.update(id='s',user_holds_physical=False,full_text_stored=False,online_location=None)
        w=dict.fromkeys(WITNESS,'');w.update(id='legacy-X',related_source='s',url=None,facts_checked=['甲','乙'],accessed_date='2026-12-20')
        self.reg=dict(schema_version='1.0.0',updated_on='2026-12-20',evidence_note='旧档',entries=[s],external_witnesses=[w]);self.raw=enc(self.reg)
        self.write(REGISTRY,self.raw);self.old=self.commit()
    def git(self,*a):
        return subprocess.check_output(['git','--no-replace-objects','-C',str(self.root),*a],stderr=subprocess.PIPE)
    def write(self,path,data):
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    def put(self,data):
        h=digest(data);self.write(f'{OBJECT_DIR}/{h}.part',data);return dict(sha256=h,bytes=len(data))
    def commit(self):
        self.git('add','-A');self.git('commit','-qm','fixture','--allow-empty');return self.git('rev-parse','HEAD').decode().strip()
    def manifest(self,raw=None):
        a=self.put(self.raw if raw is None else raw);m=dict(schema=SCHEMA,snapshot=dict(**a,parts=[a],source_count=1,witness_count=1),deltas=[],chain_tip=a['sha256']);self.write(REGISTRY,enc(m));return m
    def delta(self,m,id='new'):
        d=dict(previous_chain=m['chain_tip'],updated_on='2026-12-21',entries=[],external_witnesses=[dict(self.reg['external_witnesses'][0],id=id)],corrections=[])
        a=self.put(enc(d));m['deltas'].append(a);m['chain_tip']=digest(f"DLR-REGISTRY-R2\n{m['chain_tip']}\n{a['sha256']}\n".encode());self.write(REGISTRY,enc(m))
    def test_non_mutating_scholarly_correction_note(self):
        from scripts.registry_compat import apply
        reg = json.loads(json.dumps(self.reg))
        original = json.loads(json.dumps(reg['entries'][0]))
        note = {
            'id': 'DLR-COR-3559-01',
            'target_source': 'new-source',
            'field': 'ISBN',
            'previous_interpretation': '旧解释',
            'revised_interpretation': '修订后的审慎解释',
            'basis': ['new-witness', 'SESSION-3559 §三']
        }
        delta = {
            'previous_chain': '0' * 64,
            'updated_on': '2026-12-21',
            'entries': [dict(self.reg['entries'][0], id='new-source')],
            'external_witnesses': [dict(self.reg['external_witnesses'][0], id='new-witness')],
            'corrections': [note]
        }
        apply(reg, delta)
        self.assertEqual(reg['entries'][0], original)
        self.assertEqual(reg['external_witnesses'][0]['id'], 'legacy-X')
        self.assertEqual(reg['external_witnesses'][1]['id'], 'new-witness')
        bad = dict(delta, corrections=[dict(note, basis=['SESSION-3559 §三'])])
        with self.assertRaisesRegex(ValueError, 'witness basis'):
            apply(json.loads(json.dumps(self.reg)), bad)

    def test_legacy_unchanged(self):
        self.assertEqual(transition(self.root,self.old,self.commit())['kind'],'LEGACY_UNCHANGED')
    def test_legacy_append(self):
        self.reg['external_witnesses'].append(dict(self.reg['external_witnesses'][0],id='w2'));self.write(REGISTRY,enc(self.reg))
        self.assertEqual(transition(self.root,self.old,self.commit())['kind'],'LEGACY_CHANGE_UNJOURNALED')
    def test_legacy_delete(self):
        self.reg['external_witnesses']=[];self.write(REGISTRY,enc(self.reg));h=self.commit()
        with self.assertRaisesRegex(ValueError,'removed'):transition(self.root,self.old,h)
    def test_migration(self):
        self.manifest();h=self.commit();self.assertEqual(transition(self.root,self.old,h)['kind'],'LOSSLESS_MIGRATION')
        if shutil.which('node'):self.assertEqual(audit(self.root,h)['result'],'PASS')
    def test_legacy_dual_runtime(self):
        if not shutil.which('node'):self.skipTest('node unavailable')
        self.assertEqual(audit(self.root,self.old)['result'],'PASS')
    def test_changed_bytes(self):
        self.manifest(self.raw+b' ');h=self.commit()
        with self.assertRaisesRegex(ValueError,'byte-exact'):transition(self.root,self.old,h)
    def test_migration_with_delta(self):
        m=self.manifest();self.delta(m);h=self.commit()
        with self.assertRaisesRegex(ValueError,'byte-exact'):transition(self.root,self.old,h)
    def test_mixed_migration(self):
        self.manifest();self.write('study/new.md',b'new');h=self.commit()
        with self.assertRaisesRegex(ValueError,'isolated'):transition(self.root,self.old,h)
    def test_repair_historical_cumulative_snapshot_counts(self):
        m = self.manifest()
        self.delta(m, 'w2')
        m['snapshot']['source_count'] = 1
        m['snapshot']['witness_count'] = 2
        self.write(REGISTRY, enc(m))
        old = self.commit()
        m['snapshot']['source_count'] = 1
        m['snapshot']['witness_count'] = 1
        self.write(REGISTRY, enc(m))
        new = self.commit()
        result = transition(self.root, old, new)
        self.assertEqual(result['kind'], 'UNCHANGED')
        self.assertEqual(result['result'], 'PASS')

    def test_append(self):
        m=self.manifest();h=self.commit();self.delta(m);new=self.commit();self.assertEqual(transition(self.root,h,new)['appended_deltas'],1)
        if shutil.which('node'):self.assertEqual(audit(self.root,new)['witness_count'],2)
    def test_history_rollback(self):
        m=self.manifest();before=enc(m);self.delta(m);h=self.commit();self.write(REGISTRY,before);new=self.commit()
        with self.assertRaisesRegex(ValueError,'history'):transition(self.root,h,new)
    def test_format_rollback(self):
        self.manifest();h=self.commit();self.write(REGISTRY,self.raw);new=self.commit()
        with self.assertRaisesRegex(ValueError,'rollback'):transition(self.root,h,new)
    def test_snapshot_replacement(self):
        self.manifest();h=self.commit();self.manifest(self.raw+b' ');new=self.commit()
        with self.assertRaisesRegex(ValueError,'snapshot'):transition(self.root,h,new)

    def test_proof_gated_terminal_delta_chain_repair(self):
        from scripts.registry_transition import REPAIR_PROOF
        m = self.manifest()
        anchor = self.commit()
        self.delta(m, 'w1')
        penultimate_tip = m['chain_tip']
        m['chain_tip'] = 'f' * 64
        self.write(REGISTRY, enc(m))
        introduced = self.commit()
        bad = dict(previous_chain='f' * 64, updated_on='2026-01-02',
                   entries=[], external_witnesses=[dict(self.reg['external_witnesses'][0], id='w2')],
                   corrections=[])
        bad_ref = self.put(enc(bad))
        m['deltas'].append(bad_ref)
        m['chain_tip'] = '0' * 64
        self.write(REGISTRY, enc(m))
        old = self.commit()
        broken_blob = self.git('ls-tree', '-z', old, '--', REGISTRY)
        import re, hashlib
        match = re.fullmatch(rb'100644 blob ([0-9a-f]{40})\t([^\x00]+)\x00', broken_blob)
        self.assertIsNotNone(match)
        corrected = dict(bad, previous_chain=penultimate_tip)
        corrected_ref = self.put(enc(corrected))
        m['deltas'][-1] = corrected_ref
        m['chain_tip'] = digest(f"DLR-REGISTRY-R2\n{penultimate_tip}\n{corrected_ref['sha256']}\n".encode())
        self.write(REGISTRY, enc(m))
        proof = {
            'schema': 'DALIUREN-REGISTRY-TERMINAL-REPAIR-R1',
            'anchor_head': anchor,
            'broken_head': old,
            'broken_manifest_blob': match[1].decode(),
            'broken_manifest_chain_tip': '0' * 64,
            'anchor_chain_tip': self.manifest_at(anchor)['chain_tip'],
            'prefix_delta_count': 1,
            'total_delta_count': 2,
            'penultimate_delta_sha256': m['deltas'][0]['sha256'],
            'penultimate_expected_chain_tip': penultimate_tip,
            'old_terminal_sha256': bad_ref['sha256'],
            'old_terminal_bytes': bad_ref['bytes'],
            'old_terminal_previous_chain': 'f' * 64,
            'old_terminal_replayed_tip': digest(f"DLR-REGISTRY-R2\n{'f' * 64}\n{bad_ref['sha256']}\n".encode()),
            'new_terminal_sha256': corrected_ref['sha256'],
            'new_terminal_bytes': corrected_ref['bytes'],
            'new_terminal_previous_chain': penultimate_tip,
            'new_chain_tip': m['chain_tip'],
            'introduced_by': introduced,
            'downstream_append_by': old
        }
        self.write(REPAIR_PROOF, enc(proof))
        repaired = self.commit()
        new = self.commit()
        result = transition(self.root, repaired, new)
        self.assertEqual(result['kind'], 'UNCHANGED')
        self.assertEqual(result['result'], 'PASS')
        self.assertEqual(result['historical_repair']['kind'], 'REPAIRED_TERMINAL_DELTA_CHAIN')
        self.assertEqual(result['historical_repair']['preserved_prior_deltas'], 1)
        self.assertTrue(result['historical_repair']['original_terminal_preserved'])
        self.assertEqual(result['historical_repair']['original_terminal_delta'], bad_ref['sha256'])
        workspace_registry = load_workspace_verified(self.root)
        self.assertEqual(len(workspace_registry['external_witnesses']), 3)

    def test_proof_gated_multi_delta_tail_repair(self):
        from scripts.registry_transition import TAIL_REPAIR_PROOF
        import re
        m = self.manifest()
        self.commit()
        self.delta(m, 'prefix-witness')
        prefix_tip = m['chain_tip']
        bad1 = dict(previous_chain='f' * 64, updated_on='2026-01-02',
                    entries=[], external_witnesses=[dict(self.reg['external_witnesses'][0], id='tail-w1')],
                    corrections=[])
        raw1 = enc(bad1)
        wrong_ref1 = dict(sha256='f' * 64, bytes=len(raw1))
        self.write(f'{OBJECT_DIR}/{wrong_ref1["sha256"]}.part', raw1)
        bad_tip = digest(f"DLR-REGISTRY-R2\\n{'f' * 64}\\n{wrong_ref1['sha256']}\\n".encode())
        bad2 = dict(previous_chain=bad_tip, updated_on='2026-01-03',
                    entries=[], external_witnesses=[dict(self.reg['external_witnesses'][0], id='tail-w2')],
                    corrections=[])
        raw2 = enc(bad2)
        old_ref2 = self.put(raw2)
        m['deltas'].extend([wrong_ref1, old_ref2])
        m['chain_tip'] = digest(f"DLR-REGISTRY-R2\\n{bad_tip}\\n{old_ref2['sha256']}\\n".encode())
        self.write(REGISTRY, enc(m))
        old_chain_tip = m['chain_tip']
        old_head = self.commit()
        tree_line = self.git('ls-tree', '-z', old_head, '--', REGISTRY)
        match = re.fullmatch(rb'100644 blob ([0-9a-f]{40})\t([^\x00]+)\x00', tree_line)
        self.assertIsNotNone(match)
        old_manifest_blob = match[1].decode()

        corrected1 = raw1.replace(('f' * 64).encode(), prefix_tip.encode(), 1)
        new_ref1 = self.put(corrected1)
        next_tip = digest(f"DLR-REGISTRY-R2\\n{prefix_tip}\\n{new_ref1['sha256']}\\n".encode())
        corrected2 = raw2.replace(bad_tip.encode(), next_tip.encode(), 1)
        new_ref2 = self.put(corrected2)
        m['deltas'][-2:] = [new_ref1, new_ref2]
        m['chain_tip'] = digest(f"DLR-REGISTRY-R2\\n{next_tip}\\n{new_ref2['sha256']}\\n".encode())
        self.write(REGISTRY, enc(m))
        proof = {
            'schema': 'DALIUREN-REGISTRY-TAIL-REPAIR-R2',
            'old_head': old_head,
            'broken_head': old_head,
            'old_manifest_blob': old_manifest_blob,
            'old_chain_tip': old_chain_tip,
            'prefix_delta_count': 1,
            'prefix_chain_tip': prefix_tip,
            'old_tail': [wrong_ref1, old_ref2],
            'new_tail': [new_ref1, new_ref2],
            'new_chain_tip': m['chain_tip']
        }
        self.write(TAIL_REPAIR_PROOF, enc(proof))
        repaired = self.commit()
        new = self.commit()
        result = transition(self.root, repaired, new)
        self.assertEqual(result['kind'], 'UNCHANGED')
        self.assertEqual(result['result'], 'PASS')
        self.assertEqual(result['historical_repair']['kind'], 'REPAIRED_DELTA_TAIL')
        self.assertEqual(result['historical_repair']['preserved_prefix_deltas'], 1)
        self.assertEqual(result['historical_repair']['repaired_tail_deltas'], 2)
        self.assertTrue(result['historical_repair']['original_tail_objects_preserved'])
        workspace = load_workspace_verified(self.root)
        self.assertEqual(len(workspace['external_witnesses']), 4)

    def manifest_at(self, head):
        raw = self.git('show', f'{head}:{REGISTRY}')
        return json.loads(raw)

    def test_ci_transition_consumer_detected(self):
        path = '.github/workflows/verify-foundation.yml'
        commands = (
            'run: python scripts/registry_transition.py --head "$GITHUB_SHA"\n',
            'run: python -m scripts.registry_transition --old-head "$BASE_SHA" --head "$GITHUB_SHA"\n',
        )
        with patch.dict(registry_consumer_audit.KNOWN, {path: 'CI'}, clear=True):
            for command in commands:
                self.write(path, command.encode()); h = self.commit()
                result = registry_consumer_audit.audit(self.root, h)
                self.assertEqual(result['result'], 'PASS')
                self.assertEqual(result['direct_consumer_count'], 1)

    def test_ci_consumer_removal_still_detected(self):
        path = '.github/workflows/verify-foundation.yml'
        self.write(path, b'run: python unrelated.py\n'); h = self.commit()
        with patch.dict(registry_consumer_audit.KNOWN, {path: 'CI'}, clear=True):
            result = registry_consumer_audit.audit(self.root, h)
        self.assertEqual(result['result'], 'REVIEW_REQUIRED')
        self.assertEqual(result['missing_preview'], [path])
