from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/wanli-solstice-2877-r1.py"))


class Wanli(unittest.TestCase):
    def test_rite_has_a_different_status(self):
        self.assertEqual(R["verify"]()["named"], [1600,1602,1604,1608])
        d = R["data"]()
        d["witness"][1][4] = True
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_successive_months(self):
        self.assertEqual(str(R["verify"]()["month6"]), "1601-06-30")
        d = R["data"]()
        d["month_6"][2] = "戊辰"
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_missing_is_not_equal(self):
        out = R["verify"]()
        self.assertEqual(out["printed"], 5)
        self.assertEqual([v for (y,t),v in out["deltas"].items() if y==1601], [2,1,0,-1])
        self.assertEqual([v for (y,t),v in out["deltas"].items() if y==1608], [0]*6)

    def test_phantom_lu_column_is_rejected(self):
        d = R["data"]()
        d["observations"][2][-1] = [21,22]
        with self.assertRaises(ValueError):
            R["verify"](d)
