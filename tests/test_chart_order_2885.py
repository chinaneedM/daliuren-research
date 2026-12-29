import runpy
import unittest
from pathlib import Path

C = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/chart-order-2885-r1.py"))


class TestNextTwo(unittest.TestCase):
    def test_eight_swaps(self):
        counts, changes = C["verify"]()
        self.assertEqual(len(changes), 8)
        self.assertEqual(counts["D"][1:4], [486,486,0])

    def test_wrong_orientation(self):
        self.assertEqual(C["sequence"]("巳", 8), "巳丑酉")
        self.assertEqual(C["sequence"]("巳", 4), "巳酉丑")
        self.assertEqual(C["sequence"]("卯", 11), "卯寅丑")

    def test_omit_day_from_collective_title(self):
        d = C["data"]()
        d["pairs"][0][0] = "甲申3"
        with self.assertRaises(ValueError):
            C["verify"](d)

    def test_candidate_and_sequence_differ(self):
        _, e, f, _ = C["survey"](C["TABLES"])
        self.assertIn("己未9",f["F"])
        self.assertNotIn("己未9",e["F"])
        self.assertIn("乙酉5",e["T"])
        self.assertNotIn("乙酉5",f["T"])

    def test_candidate_is_not_a_lesson_number(self):
        d = C["data"]()
        d["cases"][2][2] = "4"
        with self.assertRaises(ValueError):
            C["verify"](d)
