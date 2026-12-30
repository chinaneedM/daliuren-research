import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / 'study' / 'research' / 'xinwei-pair-3014-r1.py'
if not SCRIPT.exists():
    SCRIPT = ROOT.parent / 'study' / 'research' / 'xinwei-pair-3014-r1.py'
if not SCRIPT.exists():
    SCRIPT = ROOT / 'xinwei-pair-3014-r1.py'
M = runpy.run_path(str(SCRIPT))

class XinweiPair3014Tests(unittest.TestCase):
    def test_original_and_variant(self):
        self.assertEqual(len(M['check']()), 7)

    def test_wrong_shape_rejected(self):
        self.assertEqual(M['invert']('己未', '辰', '子己 子子 子未 子子'), ())

    def test_fuyin_is_not_direct_solver(self):
        self.assertIsNone(M['direct']('戊午', '巳戊 巳巳 午午 午午', 0))

if __name__ == '__main__':
    unittest.main()
