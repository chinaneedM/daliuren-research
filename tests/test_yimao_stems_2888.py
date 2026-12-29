import runpy
import unittest
from pathlib import Path

H = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/yimao-stems-2888-r1.py"))


class TwoStemMethods(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(H["verify"](),["己酉12"])
        self.assertEqual(H["period"]("乙卯","丑子亥"),"空空癸")
        self.assertEqual(H["fixed"]("乙卯","丑子亥"),"丁丙丁")
        self.assertEqual(H["adjacent"]("乙卯","丑子亥"),"丁丙乙")

    def test_preserve_example_and_legend(self):
        d=H["data"]()
        d["cases"][-1][3]="乙甲乙"
        with self.assertRaises(ValueError):
            H["verify"](d)
        d=H["data"]()
        d["image_variant"]["J27"]=d["image_variant"]["J27"].replace("子","午")
        with self.assertRaises(ValueError):
            H["verify"](d)

    def test_no_nonadjacent_extrapolation(self):
        for seq in ["午寅戌","午巳午","亥子","亥子□"]:
            with self.assertRaises(ValueError):
                H["adjacent"]("辛巳",seq)

    def test_all_days_independent_anchors(self):
        for i,day in enumerate(H["Q"]["CYCLE"]):
            x=H["period"](day,H["B"])
            self.assertEqual(x.count("空"),2)
            self.assertEqual(x[H["B"].index(day[1])],day[0])
            self.assertEqual(H["fixed"](day,"子"),"甲丙戊庚壬"[i%5])
