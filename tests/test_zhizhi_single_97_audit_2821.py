import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'study' / 'research' / 'zhizhi-single-97-audit-2821-r1.py'

def chain(previous, delta_sha):
    payload = f'DLR-REGISTRY-R2\n{previous}\n{delta_sha}\n'.encode('ascii')
    return hashlib.sha256(payload).hexdigest()

class ZhizhiSingle97AuditTest(unittest.TestCase):
    def test_replay_and_summary(self):
        result = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, check=False, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads(result.stdout)
        self.assertEqual(summary['cases'], 97)
        self.assertEqual(summary['parity_first_matches_JG'], 96)
        self.assertEqual(summary['rank_then_parity_matches_JG'], 57)
        self.assertEqual(summary['order_differences'], 41)
        self.assertEqual(summary['priority_after_乙酉六'], 40)
        self.assertEqual(summary['controls'], 56)
        self.assertEqual(summary['latest_batch_page_overlaps'], 16)
        self.assertEqual(summary['latest_batch_same_slot'], 1)
        self.assertEqual(summary['latest_batch_anchor'], 1)
        self.assertEqual(summary['latest_batch_other_half'], 14)

    def test_source_registry_last_delta_integrity(self):
        manifest = json.loads((ROOT / 'docs' / 'SOURCE-REGISTRY-R1.json').read_text(encoding='utf-8'))
        last_ref = manifest['deltas'][-1]
        last_raw = (ROOT / 'docs' / 'source-registry' / 'objects' / (last_ref['sha256'] + '.part')).read_bytes()
        self.assertEqual(len(last_raw), last_ref['bytes'])
        self.assertEqual(hashlib.sha256(last_raw).hexdigest(), last_ref['sha256'])
        last = json.loads(last_raw.decode('utf-8'))
        self.assertEqual([w['id'] for w in last['external_witnesses']], ['DLR-WIT-6381'])
        self.assertEqual(last['previous_chain'], '36cd9a02d750c4667b9b1ace62b9a4cab819ec3dcd36336e61f30cb1fa92c5ea')
        self.assertEqual(manifest['chain_tip'], chain(last['previous_chain'], last_ref['sha256']))

    def test_session_2822_triage_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-online-parity-triage-2822-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['summary']['explicit_online_sequence_matches'], 4)
        self.assertEqual(data['summary']['textual_clue_not_counted_as_sequence'], 1)
        self.assertEqual(data['summary']['original_417_new_same_slot_images_this_session'], 0)

    def test_session_2823_scan_access_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-417-source-access-audit-2823-r1.json').read_text(encoding='utf-8'))
        self.assertTrue(data['verification']['file_page_metadata_verified'])
        self.assertFalse(data['verification']['pdf_bytes_downloaded'])
        self.assertFalse(data['verification']['ocr_performed'])
        self.assertEqual(data['verification']['target_folios_pending'], [65, 214, 221, 223])
        self.assertEqual(data['verification']['registered_witness'], 'DLR-WIT-6381')

if __name__ == '__main__':
    unittest.main()
