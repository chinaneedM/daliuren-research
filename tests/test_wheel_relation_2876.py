from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/wheel-relation-2876-r1.py"))


class WheelRelations(unittest.TestCase):
    def test_two_distinct_domains(self):
        v = R["verify"]()
        self.assertEqual((v["total_pairs"], v["distinct_days"]), (20,18))
        self.assertEqual(set(v["joint"]), {"癸酉","癸卯"})
        self.assertEqual(v["day_break_hits"], 4)

    def test_same_answer_different_rule(self):
        v = R["relations"](R["data"]())
        self.assertEqual(v["卯"], ("酉","子","子","午","酉"))
        self.assertEqual(v["巳"][:3], ("亥","寅","申"))
        self.assertEqual(v["戌"][:3], ("辰","丑","未"))

    def test_no_substitution(self):
        d = R["data"]()
        d["one"][4] = "己酉"
        with self.assertRaises(ValueError):
            R["verify"](d)
        d = R["data"]()
        d["early"]["general"] = "亥"
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_third_lesson_is_not_necessarily_first_transmission(self):
        q = R["Q"]["analyze"]("辛丑6")
        self.assertEqual((q["positions"],q["raw"]), ("4","卯"))
        self.assertEqual(q["lessons"][2], "申丑")
        self.assertEqual(q["lessons"][3], "卯申")
