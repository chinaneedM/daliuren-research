from pathlib import Path
import runpy
import unittest
from fractions import Fraction as F
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhu-epoch-appendix-2927-r1.py"))
class ZhuEpochAppendix2927(unittest.TestCase):
    def test_replay(self):
        a=M["verify"]()
        self.assertEqual((a["summary_match"],a["actual_discrepancies"],a["detail_match"]),(24,25,20))
    def test_winter_year_and_epoch(self):
        d=M["read"]("zhu-station-1594-2925-r1.json")
        a=M["winter"](1594,d)
        self.assertEqual((a[3],a[4],a[6],a[7]),("己卯",F(".8761"),"箕",F("5.2186")))
        self.assertEqual(M["accum"](1595)-M["accum"](1594),F("365.241949"))
    def test_missing_summary_row_is_explicit_in_detail(self):
        z,d=M["pair"](1637,2)
        self.assertEqual(M["label"](z),("丁卯",89))
        self.assertEqual(M["label"](d),("戊辰",1))
    def test_long_range_is_formula_replay_only(self):
        z,d=M["pair"](11572,0)
        self.assertEqual((M["label"](z),M["label"](d)),(("壬寅",16),("甲戌",87)))
