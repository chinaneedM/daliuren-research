from math import atan, cos, degrees, radians
from pathlib import Path
import runpy
import unittest

root = Path(__file__).resolve().parents[1] / 'study/research'
S = runpy.run_path(str(root/'apparent-time-2947-r1.py'))
P = runpy.run_path(str(root/'provincial-terms-2946-r1.py'))


class HistoricalClock(unittest.TestCase):
    def test_illustrations(self):
        # At 45 degrees the tangent factor is unity.
        direct=(45-degrees(atan(cos(radians(23+29/60+30/3600)))))*240
        self.assertAlmostEqual(direct,594.12054,places=5)
        for lon,sign in [(45,1),(135,-1),(225,1),(315,-1)]:
            sec=S['ascension_seconds'](lon)
            self.assertAlmostEqual(sec,sign*direct)
            self.assertEqual(round(sec/4),sign*149)
            self.assertLess(abs(sec-sign*596),2)

    def test_quadrant_wrap_and_terms(self):
        for lon in range(0,361,90):
            self.assertAlmostEqual(S['ascension_seconds'](lon),0)
        for lon in range(0,360,15):
            self.assertAlmostEqual(S['ascension_seconds'](lon),S['ascension_seconds'](lon+360))
            self.assertAlmostEqual(S['ascension_seconds'](lon),-S['ascension_seconds'](-lon))

    def test_shift_is_not_a_second_event(self):
        a=P['minutes']('kangxi','冬至')
        b=a['顺天府']
        for city,t in a.items():
            for q in (b-1,b,b+1,b+4):
                self.assertEqual(S['same_frame'](q,b,t-b),q-b)
        self.assertEqual(295-a['盛京'],-26)
        self.assertEqual(S['same_frame'](295,b,a['盛京']-b),4)
        self.assertEqual([S['branch'](a[k]) for k in a],list('寅卯卯寅寅'))
        self.assertEqual(S['branch'](295),'寅')
        self.assertEqual(S['branch'](325),'卯')
