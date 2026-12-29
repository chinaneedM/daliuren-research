import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/tiandun-window-2890-r1.py"))

class TiandunWindows(unittest.TestCase):
    def test_census(self):
        self.assertEqual(M["verify"](), {"total":8640,"defined_equal":5280,
            "defined_different":1920,"undefined":1440,"same_arrival_equals_fixed":720})
    def test_quoted_yi_geng_boundary(self):
        for s in "乙庚":
            self.assertEqual(M["window"](s,7)["寅"],"戊")
            self.assertEqual(M["window"](s,8)["寅"],"庚")
            self.assertEqual(M["window"](s,7)["亥"],"乙")
            self.assertEqual(M["window"](s,8)["亥"],"丁")
            self.assertNotIn("申",M["window"](s,7))
            self.assertNotIn("未",M["window"](s,8))
    def test_same_branch_different_input_and_partiality(self):
        self.assertEqual(M["row"]("乙卯","丑子亥")[2:],["丁丙丁","丁丙乙","己戊丁"])
        self.assertEqual(M["row"]("己酉","亥子丑")[2:],["乙甲乙","—甲乙","乙丙丁"])
        self.assertEqual(M["row"]("辛巳","午寅戌")[2:],["甲庚戊","—庚丙","甲壬戊"])
        with self.assertRaises(ValueError):
            M["window"]("乙",12)
