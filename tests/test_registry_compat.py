import json
import tempfile
import unittest
from pathlib import Path
from scripts.registry_compat import REGISTRY, OBJECT_DIR, SOURCE, WITNESS, load, load_workspace, digest, SCHEMA


def raw(x):
    return (json.dumps(x, ensure_ascii=False, indent=2) + '\n').encode()


class CompatTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        s = dict.fromkeys(SOURCE, ''); s.update(id='s', user_holds_physical=False, full_text_stored=False, online_location=None)
        w = dict.fromkeys(WITNESS, ''); w.update(id='legacy-X', related_source='s', url=None, facts_checked=['甲','乙'], accessed_date='2026-12-20')
        self.reg = dict(schema_version='1.0.0', updated_on='2026-12-20', evidence_note='旧档', entries=[s], external_witnesses=[w])
        self.original = raw(self.reg).replace(b'\n', b'\r\n')
        self.write(REGISTRY, self.original)

    def write(self, path, data):
        p = self.root/path; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)

    def put(self, data):
        key = digest(data); self.write(f'{OBJECT_DIR}/{key}.part', data)
        return dict(sha256=key, bytes=len(data))

    def manifest(self):
        ref = self.put(self.original)
        m = dict(schema=SCHEMA, snapshot=dict(**ref, parts=[ref], source_count=1, witness_count=1), deltas=[], chain_tip=ref['sha256'])
        self.write(REGISTRY, raw(m)); return m

    def test_legacy(self):
        self.assertEqual(load_workspace(self.root), self.reg)

    def test_manifest_exact(self):
        m = self.manifest()
        self.assertEqual(load(lambda p: (self.root/p).read_bytes()), (m,self.original,self.reg))
        self.assertEqual(load_workspace(self.root), self.reg)

    def test_delta(self):
        m = self.manifest(); after = dict(self.reg['entries'][0], notes='勘误')
        d = dict(previous_chain=m['chain_tip'],updated_on='2026-12-21',entries=[],external_witnesses=[dict(self.reg['external_witnesses'][0],id='w2')],corrections=[dict(table='entries',id='s',before=self.reg['entries'][0],after=after,reason='test',evidence='fixture')])
        ref = self.put(raw(d)); m['deltas'].append(ref); m['chain_tip'] = digest(f"DLR-REGISTRY-R2\n{m['chain_tip']}\n{ref['sha256']}\n".encode()); self.write(REGISTRY,raw(m))
        got = load_workspace(self.root); self.assertEqual(got['entries'],[after]); self.assertEqual(len(got['external_witnesses']),2)

    def test_historical_cumulative_snapshot_counts(self):
        m = self.manifest()
        d = dict(previous_chain=m['chain_tip'], updated_on='2026-12-21',
                 entries=[], external_witnesses=[dict(self.reg['external_witnesses'][0], id='w2')],
                 corrections=[])
        ref = self.put(raw(d)); m['deltas'].append(ref)
        m['chain_tip'] = digest(f"DLR-REGISTRY-R2\\n{d['previous_chain']}\\n{ref['sha256']}\\n".encode())
        # Historical writer bug: cumulative counts were placed in snapshot fields.
        m['snapshot']['source_count'] = 1
        m['snapshot']['witness_count'] = 2
        self.write(REGISTRY, raw(m))
        loaded = load_workspace(self.root)
        self.assertEqual(len(loaded['entries']), 1)
        self.assertEqual(len(loaded['external_witnesses']), 2)

    def test_arbitrary_snapshot_count_mismatch_rejected(self):
        m = self.manifest()
        m['snapshot']['witness_count'] = 7
        self.write(REGISTRY, raw(m))
        with self.assertRaisesRegex(ValueError, 'snapshot counts'):
            load_workspace(self.root)

    def test_correction_only_delta_preserves_counts(self):
        m = self.manifest()
        before = self.reg['external_witnesses'][0]
        after = dict(before, facts_checked=['勘误'])
        d = dict(previous_chain=m['chain_tip'], updated_on='2026-12-29',
                 entries=[], external_witnesses=[], corrections=[
                     dict(table='external_witnesses', id=before['id'],
                          before=before, after=after, reason='test', evidence='fixture')])
        ref = self.put(raw(d))
        m['deltas'].append(ref)
        m['chain_tip'] = digest(f"DLR-REGISTRY-R2\n{d['previous_chain']}\n{ref['sha256']}\n".encode())
        self.write(REGISTRY, raw(m))
        got = load_workspace(self.root)
        self.assertEqual(got['entries'], self.reg['entries'])
        self.assertEqual(got['external_witnesses'], [after])
        self.assertEqual(got['updated_on'], '2026-12-29')

    def test_empty_delta_rejected(self):
        m = self.manifest()
        d = dict(previous_chain=m['chain_tip'], updated_on='2026-12-29',
                 entries=[], external_witnesses=[], corrections=[])
        ref = self.put(raw(d))
        m['deltas'].append(ref)
        m['chain_tip'] = digest(f"DLR-REGISTRY-R2\n{d['previous_chain']}\n{ref['sha256']}\n".encode())
        self.write(REGISTRY, raw(m))
        with self.assertRaisesRegex(ValueError, 'invalid delta'):
            load_workspace(self.root)

    def test_legacy_analysis_note_does_not_mutate_rows(self):
        m = self.manifest()
        note = dict(id='DLR-COR-0001', date='2026-12-27',
                    target_witness_ids=['DLR-WIT-6390', 'DLR-WIT-6392', 'DLR-WIT-6393'],
                    target_records=['SESSION-2824', 'SESSION-2825', 'SESSION-2826'],
                    reason='historical analysis correction', corrected_claim='corrected claim',
                    evidence_locator='source locator', effect='no row mutation',
                    status='CORRECTION_TO_PRIOR_ANALYSIS_NOT_A_SOURCE_VARIANT')
        d = dict(previous_chain=m['chain_tip'], updated_on='2026-12-27',
                 entries=[], external_witnesses=[], corrections=[note])
        ref = self.put(raw(d)); m['deltas'].append(ref)
        m['chain_tip'] = digest(('DLR-REGISTRY-R2\n' + m['chain_tip'] + '\n' + ref['sha256'] + '\n').encode())
        self.write(REGISTRY, raw(m))
        loaded = load_workspace(self.root)
        expected = dict(self.reg, updated_on='2026-12-27')
        self.assertEqual(loaded, expected)
        self.assertEqual(loaded['entries'], self.reg['entries'])
        self.assertEqual(loaded['external_witnesses'], self.reg['external_witnesses'])

    def test_tamper(self):
        m=self.manifest(); self.write(f"{OBJECT_DIR}/{m['chain_tip']}.part",b'bad')
        with self.assertRaises(ValueError): load_workspace(self.root)

    def test_missing(self):
        m=self.manifest(); (self.root/f"{OBJECT_DIR}/{m['chain_tip']}.part").unlink()
        with self.assertRaises(FileNotFoundError): load_workspace(self.root)

    def test_symlink_file(self):
        m=self.manifest(); p=self.root/f"{OBJECT_DIR}/{m['chain_tip']}.part"; p.unlink(); target=self.root/'other'; target.write_bytes(self.original); 
        try: p.symlink_to(target)
        except (OSError, NotImplementedError): self.skipTest('symlinks unavailable')
        with self.assertRaises(ValueError): load_workspace(self.root)

    def test_symlink_parent(self):
        m=self.manifest(); p=self.root/OBJECT_DIR; target=self.root/'other'; p.rename(target); 
        try: p.symlink_to(target, target_is_directory=True)
        except (OSError, NotImplementedError): self.skipTest('symlinks unavailable')
        with self.assertRaises(ValueError): load_workspace(self.root)

    def test_duplicate(self):
        self.reg['external_witnesses'].append(self.reg['external_witnesses'][0]); self.write(REGISTRY,raw(self.reg))
        with self.assertRaises(ValueError): load_workspace(self.root)

    def test_dangling(self):
        self.reg['external_witnesses'][0]['related_source']='missing'; self.write(REGISTRY,raw(self.reg))
        with self.assertRaises(ValueError): load_workspace(self.root)
