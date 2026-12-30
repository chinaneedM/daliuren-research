from pathlib import Path
import runpy
import unittest

X = runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/wuyun-six-2991-r1.py"))
E,L = X["E"],X["L"]
R = list(X["rows"]())
label = X["label"]


class WuyunSix(unittest.TestCase):
    def test_months_and_events(self):
        m = X["starts"]()
        self.assertEqual([label(i)[0] for i in m],["1640-12-13","1641-12-03","1642-01-01","1642-01-30"])
        self.assertEqual((m[2]-m[1],m[3]-m[2]),(29,29))
        self.assertEqual([label(m[2]+n-1)[1] for n in [20,23,24]],["辛酉","甲子","乙丑"])
        self.assertEqual([label(m[3]+n-1)[1] for n in [13,14,15,16]],["癸未","甲申","乙酉","丙戌"])
        with self.assertRaises(ValueError):
            X["starts"](("戊寅","癸酉","壬辰","辛未"))

    def test_two_winters(self):
        for y,day,depart in [(1640,"丙戌","乙未"),(1641,"辛卯","庚子")]:
            a,b = X["boundaries"](y)
            self.assertEqual(label(b[0][0])[1],day)
            self.assertEqual(label(a[1][0])[:2],(str(y)+"-12-30",depart))
            with self.assertRaises(ValueError):
                X["latest"](int(a[1][0]),a)
        self.assertEqual(label(X["starts"]()[1]+16)[1],"己丑")
        self.assertEqual(label(X["starts"]()[1]+18)[1],"辛卯")

    def test_positions(self):
        self.assertEqual([r[2] for r in R],["甲寅6","乙卯5","戊寅5","壬寅9","壬辰8","己未5"])
        self.assertEqual([r[5] for r in R],[("丑",-1),("子",1),("丑",-1),("卯",1),("卯",-1),("子",1)])
        for _,_,k,_,_,(z,s),_ in R:
            self.assertEqual(s,1 if E["below"](z,int(k[2:])) in "亥子丑寅卯辰" else -1)
        self.assertEqual(len(X["recover"]("辰后")),2)
        self.assertEqual(X["recover"]("辰后 酉空"),[("卯",-1)])

    def test_tables_and_missing(self):
        self.assertEqual([r[3] for r in R],["酉辰亥","未卯亥","戌午寅",None,"辰酉寅",None])
        self.assertEqual([r[4] for r in R],["酉辰亥","未卯亥","戌午寅","未亥卯","寅未子","卯亥未"])
        for t in E["tables"]():
            self.assertEqual([t[r[2]] for r in R],[r[4] for r in R])
            self.assertEqual({k for k,v in t.items() if v=="辰酉寅"},
                             {"庚午8","壬午8","丙午8","戊午8","壬戌8","壬申8"})

    def test_start_instead_of_step(self):
        item = E["Q"]["analyze"]("壬辰8")
        self.assertEqual((item["layer"],item["positions"],item["raw"]),("贼","4","寅"))
        self.assertEqual([X["path"](g,8) for g in "辰寅"],["辰酉寅","寅未子"])
        self.assertEqual(X["N"]["placement"]("卯",-1)[4],"后")

    def test_pairs(self):
        self.assertEqual([r[6] for r in R],[
            ("丑午","丑午","子巳"),("丑巳","丑巳","子辰"),("子辰","子辰","亥卯"),
            ("丑酉","丑酉","子申"),("寅酉","丑申","丑申"),("丑巳","丑巳","子辰")])
        for _,_,k,_,_,_,pairs in R:
            solutions = [g+h for g in X["Z"] for h in X["Z"] if L["rotate"](k[:2],g,h)==k]
            self.assertEqual(len(solutions),12)
            self.assertTrue(set(pairs)<=set(solutions))
        self.assertNotEqual(L["rotate"]("壬寅","子","酉"),"壬寅9")

    def test_later_recast(self):
        early = X["N"]["placement"]("卯",-1)
        late = X["N"]["placement"]("巳",1)
        self.assertEqual(X["recover"]("辰后 酉勾 寅玄"),[("巳",1)])
        self.assertEqual(late,"虎常玄阴后贵蛇朱六勾青空")
        self.assertEqual([b for b,a,c in zip(X["Z"],early,late) if a==c],["辰","戌"])
        self.assertEqual(E["below"]("巳",8),"子")
