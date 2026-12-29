from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/jiashen-print-2872-r1.py"))


class PrintControl(unittest.TestCase):
    def test_printed_columns_only(self):
        result = R["verify"]()
        self.assertEqual((result["days"], result["overlap"]), (18, 9))
        terms = R["collate"](R["source"]())
        self.assertEqual([x for x in R["T"] if x not in terms],
                         ["冬至", "小寒", "立春", "夏至", "大暑", "大雪"])
        self.assertEqual(result["prior"], ["1644-02-04", "1644-02-05"])
        self.assertEqual([x.isoformat() for x in terms["大寒"]], ["1645-01-19", "1645-01-20"])

    def test_day_not_ordinal(self):
        p = R["collate"](R["source"]())
        self.assertEqual((p["立夏"][1] - p["立夏"][0]).days, 2)
        self.assertEqual((p["小暑"][1] - p["小暑"][0]).days, -1)
        self.assertEqual([R["cycle"](t) for t in p["清明"]], ["丙戌", "戊子"])

    def test_no_silent_repairs(self):
        for row, field, value in [(3,4,19),(5,3,None),(0,3,1),(10,2,21)]:
            d = R["source"]()
            d["table"][row][field] = value
            with self.assertRaises(ValueError):
                R["verify"](d)
        d = R["source"]()
        d["previous"]["lu"] = 26
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_festival_and_spring_are_separate(self):
        d = R["source"]()
        d["qing"]["festival"] = "丙戌"
        with self.assertRaises(ValueError):
            R["verify"](d)
        self.assertEqual(R["G"]["forward"]("丁亥","酉","子"), "戌丑寅巳")
        self.assertEqual(R["G"]["forward"]("丁亥","酉","亥"), "酉亥丑卯")

    def test_old_anchors_do_not_fix_all_lengths(self):
        base, combined = R["xinsi"](R["source"]())
        self.assertEqual(len(base), 3)
        self.assertEqual({sum(l[1:]) for l in base}, {89})
        self.assertEqual(combined, [(29, 30, 30, 29)])
