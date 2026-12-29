from pathlib import Path
from fractions import Fraction as F
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/equatorial-station-2923-r1.py"))
class EquatorialStation2923(unittest.TestCase):
    def test_rate_replay(self):
        self.assertEqual(M["verify"]()["dou"],"3.768552")
    def test_opposition_single_change(self):
        d=M["read"]("equatorial-station-2923-r1.json")
        a=M["read"]("datong-annual-2866-r1.json")
        x=M["opposition"](d,a)
        y=M["opposition"](d,a,F(-1))
        self.assertEqual(x[:5],y[:5])
        self.assertEqual(y[-1]-x[-1],F(-1))
        self.assertLess(max(map(abs,x)),F(".01"))
    def test_equatorial_half_station(self):
        self.assertEqual(F("365.2575")/24,F("15.2190625"))
        self.assertEqual(F("11.35")+6-F("365.2575")/24,F("2.1309375"))
