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
        result = subprocess.run(
            [sys.executable, str(SCRIPT)], cwd=ROOT, check=True,
            capture_output=True, text=True,
        )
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

    def test_source_registry_recent_delta_chain(self):
        manifest = json.loads((ROOT / 'docs' / 'SOURCE-REGISTRY-R1.json').read_text(encoding='utf-8'))
        last_ref, previous_ref = manifest['deltas'][-1], manifest['deltas'][-2]
        last_raw = (ROOT / 'docs' / 'source-registry' / 'objects' / (last_ref['sha256'] + '.part')).read_bytes()
        previous_raw = (ROOT / 'docs' / 'source-registry' / 'objects' / (previous_ref['sha256'] + '.part')).read_bytes()
        self.assertEqual(len(last_raw), last_ref['bytes'])
        self.assertEqual(hashlib.sha256(last_raw).hexdigest(), last_ref['sha256'])
        self.assertEqual(len(previous_raw), previous_ref['bytes'])
        self.assertEqual(hashlib.sha256(previous_raw).hexdigest(), previous_ref['sha256'])
        last, previous = json.loads(last_raw), json.loads(previous_raw)
        self.assertEqual([w['id'] for w in previous['external_witnesses']], ['DLR-WIT-6376', 'DLR-WIT-6377', 'DLR-WIT-6378', 'DLR-WIT-6379', 'DLR-WIT-6380'])
        self.assertEqual([w['id'] for w in last['external_witnesses']], ['DLR-WIT-6381', 'DLR-WIT-6382', 'DLR-WIT-6383', 'DLR-WIT-6384'])
        self.assertEqual(last['previous_chain'], chain(previous['previous_chain'], previous_ref['sha256']))
        self.assertEqual(manifest['chain_tip'], chain(last['previous_chain'], last_ref['sha256']))

    def test_session_2822_triage_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-online-parity-triage-2822-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['summary']['explicit_online_sequence_matches'], 4)
        self.assertEqual(data['summary']['textual_clue_not_counted_as_sequence'], 1)
        self.assertEqual(data['summary']['original_417_new_same_slot_images_this_session'], 0)

    def test_session_2823_ocr_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-417-ocr-triage-2823-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['summary']['cases'], 4)
        self.assertEqual(data['summary']['expected_sequences_found'], 4)
        self.assertEqual(data['summary']['manual_visual_verification_completed'], 0)
        self.assertEqual(data['control']['witness_id'], 'DLR-WIT-6293')

if __name__ == '__main__':
    unittest.main()
