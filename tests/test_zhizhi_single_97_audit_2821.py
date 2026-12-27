import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'study' / 'research' / 'zhizhi-single-97-audit-2821-r1.py'

class ZhizhiSingle97AuditTest(unittest.TestCase):
    def test_replay_and_summary(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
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

    def test_session_2822_registry_delta_integrity(self):
        manifest = json.loads((ROOT / 'docs' / 'SOURCE-REGISTRY-R1.json').read_text(encoding='utf-8'))
        ref = manifest['deltas'][-1]
        raw = (ROOT / 'docs' / 'source-registry' / 'objects' / (ref['sha256'] + '.part')).read_bytes()
        self.assertEqual(len(raw), ref['bytes'])
        self.assertEqual(hashlib.sha256(raw).hexdigest(), ref['sha256'])
        self.assertEqual(manifest['chain_tip'], '36cd9a02d750c4667b9b1ace62b9a4cab819ec3dcd36336e61f30cb1fa92c5ea')
        delta = json.loads(raw.decode('utf-8'))
        self.assertEqual([w['id'] for w in delta['external_witnesses']], [
            'DLR-WIT-6376', 'DLR-WIT-6377', 'DLR-WIT-6378', 'DLR-WIT-6379', 'DLR-WIT-6380'
        ])

    def test_session_2822_triage_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-online-parity-triage-2822-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['summary']['explicit_online_sequence_matches'], 4)
        self.assertEqual(data['summary']['textual_clue_not_counted_as_sequence'], 1)
        self.assertEqual(data['summary']['original_417_new_same_slot_images_this_session'], 0)

if __name__ == '__main__':
    unittest.main()
