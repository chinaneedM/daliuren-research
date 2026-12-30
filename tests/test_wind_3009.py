from pathlib import Path
import runpy
import unittest

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/wind-3009-r1.py"))
S,T=R["SCAN"],R["TEXT"]
Z=R["Z"]
f=R["series"]


class WindReadings(unittest.TestCase):
    def test_columns(self):
        self.assertEqual([R["fit"](r) for r in S],[[(0,"申",-1)],[(2,"寅",-1)],[(2,"申",-1)]])
        self.assertEqual([R["errors"](a,b) for a,b in zip(S,T,strict=True)],[(8,),(6,8,11),()])
        self.assertEqual([R["errors"](a,f(b)) for a,b in zip(S,"申寅申",strict=True)],[(),(6,11),(10,12)])
        with self.assertRaises(ValueError):
            f("寅",2)

    def test_merge(self):
        self.assertEqual(R["pairs"](S[1:]),[(4,"寅","申",0,4)])
        self.assertEqual(R["pairs"](T[1:]),[(4,"寅","申",1,3)])
        self.assertEqual(len(R["support"](*S[1:])),20)
        self.assertEqual(len(R["support"](*T[1:])),22)
        self.assertEqual(R["support"](*T[1:])-R["support"](f("申"),f("寅")),{(8,"午")})

    def test_cases(self):
        self.assertEqual(R["match"](),[("固定","申",(4,))])
        # Without fixing the position, the last transmission hits a different rule.
        self.assertEqual(f("寅")[4],"戌")
        self.assertEqual(f("申")[4],"辰")
        self.assertEqual(f("寅")[3],"亥")
        self.assertEqual([m for m,z in enumerate(f("申"),1) if z=="巳"],[4])
        self.assertEqual([m for m,z in enumerate(f("寅"),1) if z=="巳"],[10])

    def test_blind(self):
        actual=[R["C"]["invert"](x) for x in R["CHARTS"].values()]
        self.assertEqual([(r[0],r[1]) for r in actual],[("己巳4","戌"),("丁酉3","丑"),("甲寅8","申")])
        self.assertTrue(all(books==(ink,)*3 for _,_,books,ink in actual))

    def test_positions(self):
        a=R["above"]
        self.assertEqual((a("未","戌","丑"),a("巳","戌","丑")),("辰","寅"))
        self.assertEqual((a("酉","丑","卯"),a("申","丑","卯")),("未","午"))
        self.assertEqual((a("酉","丑","未"),a("申","丑","未")),("卯","寅"))
        self.assertEqual(R["W"]["recover"]("丑朱 巳空 未常"),[("亥",1)])
        self.assertEqual(R["N"]["placement"]("亥",1)[Z.index("午")],"虎")
        self.assertEqual(a("寅","申","卯"),"未")
        strip=R["N"]["window"](Z.index("寅"))
        self.assertEqual([strip[Z.index(z)] for z in "子巳戌"],["·","丁","壬"])

    def test_calendar(self):
        a,b=R["timeline"]()
        self.assertEqual(a[1],("1638-01-17","丁酉"))
        self.assertEqual(b[1],("1638-04-19","己巳"))
        self.assertTrue(all(a[3]+b[3]))
        self.assertEqual(R["A"]["label"](next(R["dates"]())[1]+3)[1],"庚子")
