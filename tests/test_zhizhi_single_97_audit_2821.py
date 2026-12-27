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

if __name__ == '__main__':
    unittest.main()
