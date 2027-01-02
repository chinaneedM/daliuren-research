import json
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from scripts.registry_compat import REGISTRY, OBJECT_DIR, SOURCE, WITNESS, SCHEMA, digest
from scripts.registry_transition import audit, transition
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
