import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/moon-lodges-2978-r1.py"))
mo, house = M["month"], M["HOUSE"]


class MoonLodges(unittest.TestCase):
    def test_map(self):
        self.assertEqual(len(house), 28)
        self.assertEqual(len(set(house.values())),12)
        self.assertEqual(house["娄"],house["奎"])
        self.assertEqual(house["心"]+house["尾"],"卯寅")
        with self.assertRaises(ValueError):
            mo(13)

    def test_january(self):
        a,b = mo(1), mo(1,omit=True)
        self.assertEqual(a[:14],"室壁奎奎娄胃昴毕觜参井井鬼柳")
        self.assertEqual(b[:15],M["JANUARY"])
        self.assertEqual((a[13],b[13]),("柳","星"))
        self.assertEqual(house[a[13]],house[b[13]])
        self.assertEqual((a[21],b[21]),("亢","氐"))
        self.assertEqual((house[a[11]],house[b[11]]),("未","未"))
        self.assertEqual((house[a[4]],house[b[4]]),("戌","酉"))

    def test_other_examples(self):
        for omit in [True,False]:
            self.assertEqual(mo(6,omit=omit)[1],"柳")
            self.assertEqual(mo(8,omit=omit)[:5],"角亢氐氐房")
            self.assertEqual(mo(9,omit=omit)[13],"壁")
        self.assertEqual(mo(10,"尾")[:29],mo(10)[1:])

    def test_same_date(self):
        for table in [M["DATES"],M["V9"]]:
            self.assertEqual(M["collisions"](table),{(9,26):("午","酉"),(9,27):("午","酉")})
        self.assertEqual(M["DATES"]["午"][10],(19,21))
        self.assertEqual(M["V9"]["午"][10],(19,20,21))

    def test_scope(self):
        rows = [M["tally"](t,omit) for omit in (False,True) for t in "心尾"]
        self.assertEqual(rows,[(98,135,47,13,21,46),(101,135,44,15,24,46),
                               (110,135,39,13,26,46),(110,135,39,13,26,46)])
        self.assertEqual(M["tally"](days=29)[1],132)

    def test_alias(self):
        for m in range(1,13):
            a,b = mo(m,"心",False,"张井翼氐"),mo(m,"心",True,"奎张井翼氐")
            self.assertEqual(list(map(house.get,a)), list(map(house.get,b)))
        self.assertNotEqual(mo(1,"心",False,"张井翼氐"),mo(1,"心",True,"奎张井翼氐"))

    def test_scan(self):
        for table,skip,d,overlap,exact in [
              (M["DATES"],M["UNCERTAIN"],30,122,27),(M["DATES"],M["UNCERTAIN"],29,119,28),
              (M["V9"],set(),30,125,29),(M["V9"],set(),29,121,30)]:
            cases=dict(M["variants"](d,skip,table))
            self.assertEqual(len(cases),256)
            self.assertEqual(max(x[0] for x in cases.values()),overlap)
            self.assertEqual(max(x[3] for x in cases.values()),exact)
            self.assertEqual({k for k,v in cases.items() if v[0]==overlap},
                             {("心",False,"张井翼氐"),("心",True,"奎张井翼氐")})
            self.assertEqual({k for k,v in cases.items() if v[3]==exact},
                             {("心",False,"奎井翼氐")})

    def test_tenth_nonidentifiability(self):
        def days(first,stay):
            return {b:sorted(a) for (b,m),_,a in M["compare"](first,False,stay,skip=set()) if m==10}
        a = days("尾",M["STAY"])
        b = days("心",M["STAY"][:-1])
        self.assertEqual(a,{"子":[6,7,8],"酉":[14,15,16],"午":[22,23,24,25],"卯":[]})
        self.assertEqual(b,{**a,"卯":[1]})
        self.assertEqual(mo(9,stay=M["STAY"][:-1])[13],"奎")
