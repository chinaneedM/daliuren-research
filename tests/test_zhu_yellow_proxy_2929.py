from pathlib import Path
from fractions import Fraction as F
import runpy,unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhu-yellow-proxy-2929-r1.py"))
class ZhuYellowProxy2929(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(M["verify"](),dict(max_total=39,best=[1666],full_bound_matches=[1666,1667,1668]))
    def test_terminal_rate_and_distinct_cycles(self):
        p=M["Proxy"]()
        self.assertEqual(p.R[-1]+F(".3125")*p.r[-1],F("91.3125"))
        self.assertNotEqual(p.C,p.oldC)
    def test_not_unique_by_boundaries(self):
        p=M["Proxy"]()
        self.assertEqual(p.counts(1666,"literal"),[1666,27,12])
        self.assertEqual(p.counts(1667,"literal"),[1667,26,12])
