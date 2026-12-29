from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/guide-month-2869-r1.py"))


class GuideMonth(unittest.TestCase):
    def test_joint_cases(self):
        self.assertEqual(R["verify"]()["paired"],
                         ["酉酉","酉酉","酉酉","戌酉","酉申","酉申"])
        rows = {r["name"]:r for r in R["rows"]()}
        self.assertEqual(rows["日晕校读"]["pair"], "申未")
        self.assertEqual(rows["广陵前邻"]["civil_pair"], "子")
        self.assertEqual(rows["广陵前邻"]["pair"], "子亥")
        self.assertEqual(rows["广陵后邻"]["pair"], "戌")

    def test_hidden_inputs(self):
        t = R["read"]()["branches"]
        for k in ("guide_yin","cunyan_yin"):
            self.assertEqual(R["hidden"](t,k,"split"), [(1,3,"子","亥")])
            self.assertEqual(len(R["hidden"](t,k,"yin_only")), 12)
        self.assertEqual(len(R["hidden"](t,"guide_yin","together")), 4)
        self.assertEqual(R["inverse"]("丁亥","酉","戌丑寅巳"), ["子"])

    def test_no_silent_emendation(self):
        d = R["read"]()
        d["branches"]["cunyan_yin"] = d["branches"]["guide_yin"]
        with self.assertRaises(ValueError):
            R["verify"](d)
        for k,v in [("title_month",12),("recorded","亥"),("upper","酉亥丑卯")]:
            d = R["read"]()
            d["observations"][2][k] = v
            with self.assertRaises(ValueError):
                R["verify"](d)
        d = R["read"]()
        d["table_1641"][0][3] = 9
        with self.assertRaises(ValueError):
            R["verify"](d)
