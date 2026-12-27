import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from scripts.registry_compat import REGISTRY, OBJECT_DIR, SOURCE, WITNESS, SCHEMA, digest, load_pinned

MODULE = Path(__file__).resolve().parents[1] / 'scripts/registry_pinned_replay.mjs'
NODE = r'''
const {loadPinned}=await import(process.argv[1]);
const {execFileSync}=await import('node:child_process');
const {createHash}=await import('node:crypto');
const [repo,head]=process.argv.slice(2), bindings={};
const git=(...a)=>execFileSync('git',['--no-replace-objects','-C',repo,...a]);
const out=loadPinned(path=>{
 const m=/^100644 blob ([0-9a-f]{40})\t([^\0]+)\0$/.exec(git('ls-tree','-z',head,'--',path).toString('utf8'));
 if(!m||m[2]!==path)throw Error('invalid path');
 const b=git('cat-file','blob',m[1]);
 if(createHash('sha1').update(Buffer.from(`blob ${b.length}\0`)).update(b).digest('hex')!==m[1])throw Error('blob mismatch');
 bindings[path]=m[1];return b;
});
console.log(JSON.stringify({registry:out.registry,bindings,sha256:createHash('sha256').update(out.raw).digest('hex')}));
'''

def encode(x):
    return (json.dumps(x, ensure_ascii=False, indent=2)+'\n').encode()


@unittest.skipUnless(shutil.which('git'), 'git unavailable')
class PinnedRegistryTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup); self.root=Path(tmp.name)
        self.git('init','-q');self.git('config','user.name','Fixture');self.git('config','user.email','fixture@example.invalid');self.git('config','core.autocrlf','false')
        s=dict.fromkeys(SOURCE,'');s.update(id='s',user_holds_physical=False,full_text_stored=False,online_location=None)
        w=dict.fromkeys(WITNESS,'');w.update(id='legacy-X',related_source='s',url=None,facts_checked=['甲','乙'],accessed_date='2026-12-20')
        self.reg=dict(schema_version='1.0.0',updated_on='2026-12-20',evidence_note='旧档',entries=[s],external_witnesses=[w]);self.raw=encode(self.reg)
        self.write(REGISTRY,self.raw);self.old=self.commit()
    def git(self,*a):
        return subprocess.check_output(['git','--no-replace-objects','-C',str(self.root),*a],stderr=subprocess.PIPE)
    def write(self,path,data):
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    def put(self,data):
        h=digest(data);self.write(f'{OBJECT_DIR}/{h}.part',data);return dict(sha256=h,bytes=len(data))
    def commit(self):
        self.git('add','-A');self.git('commit','-qm','fixture');return self.git('rev-parse','HEAD').decode().strip()
    def manifest(self):
        a=self.put(self.raw);m=dict(schema=SCHEMA,snapshot=dict(**a,parts=[a],source_count=1,witness_count=1),deltas=[],chain_tip=a['sha256']);self.write(REGISTRY,encode(m));return m
    def node(self,h):
        if not shutil.which('node'):self.skipTest('node unavailable')
        return json.loads(subprocess.check_output(['node','--input-type=module','-e',NODE,MODULE.as_uri(),str(self.root),h],stderr=subprocess.PIPE))
    def compare(self,h):
        m,raw,reg,bindings=load_pinned(self.git,h)
        self.assertEqual(self.node(h),dict(registry=reg,bindings=bindings,sha256=digest(raw)))
        return bindings
    def test_legacy_pinned(self):
        self.assertEqual(set(self.compare(self.old)),{REGISTRY})
    def test_manifest_pinned(self):
        self.manifest();h=self.commit();self.assertEqual(len(self.compare(h)),2)
        self.write(REGISTRY,b'bad');self.assertEqual(len(self.compare(h)),2)
    def test_delta_pinned(self):
        m=self.manifest(); d=dict(previous_chain=m['chain_tip'],updated_on='2026-12-21',entries=[],external_witnesses=[dict(self.reg['external_witnesses'][0],id='new')],corrections=[])
        a=self.put(encode(d));m['deltas'].append(a);m['chain_tip']=digest(f"DLR-REGISTRY-R2\n{m['chain_tip']}\n{a['sha256']}\n".encode());self.write(REGISTRY,encode(m));h=self.commit();self.assertEqual(len(self.compare(h)),3)
    def test_legacy_analysis_note_does_not_mutate_rows_pinned(self):
        m=self.manifest()
        note=dict(id='DLR-COR-0001',date='2026-12-27',
                  target_witness_ids=['DLR-WIT-6390','DLR-WIT-6392','DLR-WIT-6393'],
                  target_records=['SESSION-2824','SESSION-2825','SESSION-2826'],
                  reason='historical analysis correction',corrected_claim='corrected claim',
                  evidence_locator='source locator',effect='no row mutation',
                  status='CORRECTION_TO_PRIOR_ANALYSIS_NOT_A_SOURCE_VARIANT')
        d=dict(previous_chain=m['chain_tip'],updated_on='2026-12-27',entries=[],external_witnesses=[],corrections=[note])
        a=self.put(encode(d));m['deltas'].append(a);m['chain_tip']=digest(('DLR-REGISTRY-R2\n'+m['chain_tip']+'\n'+a['sha256']+'\n').encode())
        self.write(REGISTRY,encode(m));h=self.commit()
        replayed=self.node(h)['registry']
        expected=dict(self.reg,updated_on='2026-12-27')
        self.assertEqual(replayed,expected)
        self.assertEqual(replayed['entries'],self.reg['entries'])
        self.assertEqual(replayed['external_witnesses'],self.reg['external_witnesses'])
        self.assertEqual(len(self.compare(h)),3)

    def test_missing_pinned(self):
        m=self.manifest();(self.root/f"{OBJECT_DIR}/{m['chain_tip']}.part").unlink();h=self.commit()
        with self.assertRaises(ValueError):load_pinned(self.git,h)
        with self.assertRaises(subprocess.CalledProcessError):self.node(h)
    def test_corrupt_pinned(self):
        m=self.manifest();self.write(f"{OBJECT_DIR}/{m['chain_tip']}.part",b'corrupt');h=self.commit()
        with self.assertRaises(ValueError):load_pinned(self.git,h)
        with self.assertRaises(subprocess.CalledProcessError):self.node(h)
    def test_short_sha(self):
        with self.assertRaises(ValueError):load_pinned(self.git,self.old[:12])
