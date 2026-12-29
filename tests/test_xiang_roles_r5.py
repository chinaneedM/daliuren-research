from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/xiang-roles-check-r5.py"))


class ReadingRoles(unittest.TestCase):
    def test_separate_filters(self):
        r = R["verify"]()
        self.assertEqual((r["bieze"],r["bazhuan"],r["distinct"]), (9,16,7))
        self.assertEqual(r["wheel"],(8,9))
        self.assertEqual(r["variance"], [("甲寅4","F","亥丑丑")])

    def test_do_not_add_positions(self):
        for idx, col, val in [(0,6,"午"),(1,6,"巳"),(5,7,"酉"),(5,6,"酉"),
                              (10,2,"酉"),(11,2,"亥")]:
            d = R["load"]()
            d["examples"][idx][col] = val
            with self.assertRaises(ValueError):
                R["verify"](d)

    def test_hold_edition(self):
        d = R["load"]()
        d["wheel"]["six"][4] = "己丑"
        with self.assertRaises(ValueError):
            R["verify"](d)
        self.assertEqual(R["form"]("己未",2)[1], "酉亥酉亥")
        self.assertEqual(R["form"]("己未",10)[1], "巳卯巳卯")
        self.assertEqual(R["form"]("己未",2)[3], "亥")
