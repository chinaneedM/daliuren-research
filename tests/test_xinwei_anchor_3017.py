import runpy
import unittest
from datetime import date
from fractions import Fraction as F
from pathlib import Path

D = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' / 'datong-dingyou-2964-r1.py'))

class XinweiWinterAnchor3017Tests(unittest.TestCase):
    def test_prior_model_matches_reported_datong_label(self):
        w = D['winter'](1631)
        self.assertEqual(w, date(1630,12,21).toordinal()+F('0.935'))
        self.assertEqual(D['label'](w), ('1630-12-21', '癸巳', '亥正一'))

    def test_ganzhi_next_day_and_lunar_eclipse_day(self):
        self.assertEqual(D['label'](date(1630,12,22).toordinal())[1], '甲午')
        self.assertEqual(D['label'](date(1631,5,15).toordinal())[1], '戊午')

    def test_label_only_translation_insufficient(self):
        old_lo, old_hi = F('22.24'), F('22.48')
        new_lo, new_hi = F('25.24'), F('25.48')
        self.assertEqual(new_lo-old_hi, F('2.76'))
        self.assertEqual(new_hi-old_lo, F('3.24'))
        self.assertLess(new_hi-old_lo, F('8.157'))

if __name__ == '__main__':
    unittest.main()
