from fractions import Fraction
from pathlib import Path
import runpy
import unittest


R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       'study/research/provincial-terms-2948-r1.py'))
obs, align = R["obs"], R["align"]


class D8Yearbooks(unittest.TestCase):
    def test_three_complete_columns(self):
        expected = {"顺天府":0, "浙江":15, "福建":12, "江南":9, "山东":3}
        for term in ("夏至", "小暑", "小雪"):
            found = obs("q31", term, "顺天府")
            self.assertEqual(found, expected)
            self.assertEqual(align(found,"顺天府"), {"浙江":0,"福建":0,"山东":0})
        self.assertEqual([R["A"]["clock"](row) for row in R["D"]["q31"]["小雪"]],
                         [834,849,846,843,837])

    def test_relative_only_agreement_in_earlier_year(self):
        for term in ("立春","雨水"):
            row = R["A"]["deltas"]("qianlong",term,"浙江")
            self.assertEqual(align(row,"浙江"), dict.fromkeys(("盛京","三姓","福建","山东"),0))
            self.assertEqual(obs("q31","小暑","浙江")["山东"],row["山东"])

    def test_small_thumbnail_does_not_fix_quarters(self):
        res = R["residue"]
        self.assertEqual(res(R["D"]["q33"]["小雪分位候选"]), [0,0,12,9,3])
        self.assertEqual([v % 15 for v in obs("q31","小雪","顺天府").values()], [0,0,12,9,3])
        self.assertEqual(res([4,4]), [0,0])
        with self.assertRaises(ValueError):
            obs("q33","小雪分位候选","顺天府")
        with self.assertRaises(ValueError):
            res([1,15])

    def test_unread_and_joint_rows(self):
        row = obs("q43","雨水","福建")
        self.assertEqual(row, {"福建":0,"江苏":-3,"山东安徽":-9})
        self.assertEqual(align(row,"福建"), {"江苏":0})
        with self.assertRaises(ValueError):
            obs("q43","雨水","顺天府")
        self.assertEqual(obs("q43","雨水","顺天府",blank_zero=True),
                         {"顺天府":0,"浙江":15,"福建":12,"江苏":9,"山东安徽":3})

    def test_full_block_signed_residuals(self):
        T = R["T"]
        self.assertEqual(len(T),24)
        self.assertEqual(T["吉林"][-1], T["朝鲜"][-1])
        self.assertEqual(R["exceptions"](), {"山东":-220,"安徽":44})
        self.assertEqual(R["exceptions"](60), {"山东":-220})
        for place,(side,d,m,s,delay) in T.items():
            self.assertEqual((d*3600+m*60+s+450)//900 == delay,
                             place not in ("山东","安徽"))
            self.assertEqual(R["offsets"]()[place][1],delay*(60 if side=="东" else -60))

    def test_two_parameter_tables_and_printed_times(self):
        t = R["offsets"]()
        z,s = t["浙江"],t["山东"]
        self.assertEqual(z[1]-s[1],720)
        self.assertEqual(z[0]-s[0],Fraction(2428,5))
        self.assertEqual(720-(z[0]-s[0]),Fraction(1172,5))
        old = R["A"]["D"]["wyg_790_626"]
        self.assertEqual(R["A"]["converted"](old["山东"]), (540,540))
        self.assertEqual(z[0], R["A"]["converted"](old["浙江"])[0])
        self.assertEqual(t["山东"][1],t["安徽"][1])
        self.assertNotEqual(t["山东"][0],t["安徽"][0])

    def test_time_cannot_restore_a_unique_angle(self):
        candidates = R["nearest_minute_candidates"](3)
        self.assertEqual(candidates, list(range(38,53)))
        self.assertEqual(candidates,[a for a in range(360*60) if round(a*4/60)==3])
        self.assertNotIn(100,candidates)
        self.assertNotIn(34,candidates)
