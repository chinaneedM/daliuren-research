from pathlib import Path
import runpy
import unittest
from fractions import Fraction as F
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/solar-boundary-time-2920-r1.py"))
class SolarBoundaryTime2920(unittest.TestCase):
    def test_full_replay(self):
        self.assertEqual(M["verify"](),dict(years=8,rates=2922,tables=7,angle_rejected=6))
    def test_two_adjoining_widths_only(self):
        d=M["read"]("solar-boundary-time-2920-r1.json")
        a,b=(list(map(F,d["widths_"+k])) for k in ("base","alt"))
        self.assertEqual([j-i for i,j in zip(a,b)],[0]*9+[-1,1,0])
    def test_independent_calendar_control(self):
        _,a=M["crossing"](1525,F("13.3585"))
        _,b=M["crossing"](1525,F("12.3585"))
        self.assertEqual((a[1],b[1]),("乙酉","甲申"))
    def test_local_mean_time_compatibility_is_not_global_angle_compatibility(self):
        d=M["read"]("solar-boundary-time-2920-r1.json")
        self.assertEqual(d["mean_time_bad_base"]["L"],[])
        self.assertEqual(d["mean_time_bad_alt"]["L"],["丑→子"])
        l,u=map(F,d["equal_angle_base_bounds"]["L"])
        self.assertGreater(l,u)
