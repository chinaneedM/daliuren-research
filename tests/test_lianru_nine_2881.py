from pathlib import Path
import runpy
import unittest

L = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/lianru-nine-2881-r1.py"))


class Nine(unittest.TestCase):
    def test_held_out_nine(self):
        x = L["verify"]()
        self.assertEqual(len(x["hits"]),9)
        self.assertEqual(x["hits"]["丁酉"],"")
        self.assertEqual(x["hits"]["壬戌"],"子")
        self.assertEqual(x["hits"]["戊戌"],"午")

    def test_upper_on_day_separates_seats(self):
        x = L["verify"]()
        self.assertTrue({"丑","戌"} <= set(x["initial_only"]))
        self.assertEqual(x["inferred"],["戌"])

    def test_mutation(self):
        for row in ("jw43","na83"):
            d = L["data"]()
            d[row][-1][-1] = "申"
            with self.assertRaises(ValueError):
                L["verify"](d)

    def test_do_not_read_the_fifth_marker_as_a_sequence(self):
        d = L["data"]()
        for row in ("jw43","na83"):
            d[row][4][-1] = "午"
        with self.assertRaises(ValueError):
            L["verify"](d)
