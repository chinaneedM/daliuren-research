from pathlib import Path
import runpy
import unittest

N = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/no-ke-2880-r1.py"))


class NoKe(unittest.TestCase):
    def test_two_routes_one_result(self):
        s = N["verify"]()
        self.assertEqual(len(s["wells"]), 6)
        for d in ("丁未","己未"):
            self.assertEqual(N["specialist"](d,6)[-1], N["as_well"](d))

    def test_different_general_hour(self):
        self.assertEqual(N["verify"]()["examples"][2], ("己未3","巳卯巳卯","卯寅丑","丑巳巳"))
        self.assertEqual(N["specialist"]("庚申",3)[-2], "亥子丑")

    def test_do_not_extend_to_xinchou(self):
        self.assertNotEqual(N["verify"]()["forced"], N["as_well"]("辛丑"))
        with self.assertRaises(ValueError):
            N["specialist"]("辛丑",6)
        with self.assertRaises(ValueError):
            N["as_well"]("乙未")

    def test_no_silent_emendation(self):
        d = N["data"]()
        d["jw21_special"][0] = "癸丑"
        with self.assertRaises(ValueError):
            N["verify"](d)

    def test_two_lists_are_distinct(self):
        d = N["data"]()
        d["wujing"]["five"][-1] = "辛丑"
        with self.assertRaises(ValueError):
            N["verify"](d)
