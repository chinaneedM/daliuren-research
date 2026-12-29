from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/xing-two-charts-2873-r1.py"))


class TwoCharts(unittest.TestCase):
    def test_one_match_for_each_plate(self):
        a = R["verify"]()
        self.assertEqual(a["reverse"], [[("壬辰","午")]]*2)
        self.assertEqual(a["dates"][1], "1599-10-04")

    def test_dont_borrow_missing_title(self):
        a = R["verify"]()
        self.assertEqual(a["counts"]["T"], [8,2,0])
        for k in "KDF":
            self.assertEqual(a["counts"][k], [13,2,2])

    def test_same_transmissions_different_lessons(self):
        a = R["verify"]()["alternatives"]
        self.assertEqual([x[1] for x in a["壬午"]], ["戌酉申","寅子戌"])
        self.assertEqual([x[1] for x in a["壬申"]], ["戌酉申","午辰寅"])
        self.assertEqual([x[0] for x in a["壬午"]], ["戌酉巳辰","酉未辰寅"])

    def test_variant_not_silent_replacement(self):
        for key, value in (("day","壬申"),("day","壬午"),("hour","辰")):
            d = R["source"]()
            d[key] = value
            with self.assertRaises(ValueError):
                R["verify"](d)
        d = R["source"]()
        d["alternate"]["literal43"] = 28
        with self.assertRaises(ValueError):
            R["verify"](d)
