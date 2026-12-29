from pathlib import Path
from fractions import Fraction as F
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhu-station-1594-2925-r1.py"))
class ZhuStation15942925(unittest.TestCase):
    def test_exact_replay(self):
        self.assertEqual(M["verify"](),{"red_exact":12,"opposite_max":"13/2000"})
    def test_origin_is_not_anchor(self):
        d=M["read"]("zhu-station-1594-2925-r1.json")
        self.assertEqual(M["red_replay"](d,"箕"),M["red_replay"](d,"角"))
        self.assertEqual(M["red_replay"](d,"虚六"),M["red_replay"](d,"角"))
    def test_periods_and_non_imputation(self):
        d=M["read"]("zhu-station-1594-2925-r1.json")
        for k in ("red","yellow"):
            self.assertEqual(M["starts"](M["widths"](d,k))[1],F("365.25"))
        self.assertGreater(F(d["pdf_extraction_alternatives"]["毕"]),F("16.35"))
