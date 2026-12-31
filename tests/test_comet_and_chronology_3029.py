import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' / 'comet-and-chronology-3029-r1.py'))


class CometAndChronology3029Tests(unittest.TestCase):
    def test_calendar_controls(self):
        c = M['chronology']()
        self.assertEqual(c['fang_gz'], '丙子')
        self.assertEqual(c['fang_wei_seventh_day'], 6)
        self.assertEqual(c['days_after_last_shu_sixth'], 6)
        self.assertEqual(c['shu_sixth_length'], 30)
        self.assertEqual(c['comet_gz'], '丙寅')
        self.assertEqual(c['comet_next_gz'], '丁卯')
        self.assertEqual(c['comet_wei_eleventh_day'], 4)
        self.assertEqual(c['huaxin_gz'], '戊午')

    def test_epoch_identity(self):
        for star,(a,d,_,_) in M['STARS'].items():
            aa,dd = M['position'](star,2451545.0)
            self.assertAlmostEqual(aa,a,places=9)
            self.assertAlmostEqual(dd,d,places=9)

    def test_strip_geometry(self):
        f = M['strip_distance']
        self.assertEqual(f(0,0,350,10),0)
        self.assertAlmostEqual(f(20,0,350,10),10)
        self.assertAlmostEqual(f(180,30,350,10),60)
        self.assertAlmostEqual(f(15,90,350,10),0,places=12)

    def test_candidate_robustness(self):
        for pm in (False,True):
            r = {n:d for n,_,_,d in M['candidate_rows'](pm)}
            self.assertEqual(r['sigma Leo'],0)
            self.assertGreater(r['alpha Com'],5)
            self.assertGreater(r['gamma Vir'],3)
            self.assertEqual(r['delta Leo'],0)


if __name__ == '__main__':
    unittest.main()
