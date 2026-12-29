from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/song-leiji-2874-r1.py"))


class BoundsAndTime(unittest.TestCase):
    def test_keep_twenty(self):
        self.assertEqual(R["verify"]()["variants"], [("卯","氐",20,2)])
        d = R["source"]()
        d["leiji"][8][5] = 2
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_separate_units(self):
        c = R["calendar"](R["source"]())
        self.assertEqual([v[0] for v in c if not v[4]], list("酉午巳子"))
        self.assertEqual(c[2][3], (6,7))
        self.assertTrue(all(c[i][-1][0][0] == 1 for i in range(12)))

    def test_global_shift(self):
        r = R["verify"]()
        self.assertEqual(r["constant_shift_upper_bound"], [7,6])
        self.assertEqual(r["same_day_and_hour"], [(0,0),(11,0)])
        self.assertEqual(R["best_translation"]([([(0,0)],), ([(0,3600)],)], 0), 1)

    def test_start_follows_last(self):
        d = R["source"]()
        d["ends"][0][2] = 0
        with self.assertRaises(ValueError):
            R["verify"](d)
