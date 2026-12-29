from pathlib import Path
import runpy
import unittest
from fractions import Fraction as F
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhu-annual-ingress-2930-r1.py"))
class ZhuAnnualIngress2930(unittest.TestCase):
    def test_two_years_and_crossings(self):
        v=M["verify"]()
        self.assertEqual((v["ingresses"],v["same_days"],v["different_ke"]),(24,24,9))
        self.assertLess(v["max_hours"],.125)
    def test_year_length_not_annual_angle(self):
        E=M["E"]
        L=E["accum"](1595)-E["accum"](1594)
        self.assertEqual(L,F("365.241949"))
        self.assertEqual(L+F(".0075")-F(".0138"),F("365.235649"))
    def test_direct_path_cyclic_extension(self):
        p=M["direct_position"];L=F("365.241949")
        for x in (F(-1,2),F(0),L/2,F(1),L):
            self.assertEqual(p(x+L,L)-p(x,L),L)
    def test_phase_empty_at_touching_endpoint(self):
        self.assertEqual(M["phase"]([F(0),F(1)],[0,2]),(1,1,1))
