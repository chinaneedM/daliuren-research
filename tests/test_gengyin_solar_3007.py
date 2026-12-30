from fractions import Fraction as F
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/gengyin-solar-3007-r1.py"))
minutes=R["minutes"]


class GengyinSolar(unittest.TestCase):
    def test_positions(self):
        self.assertEqual(R["position"]("亥",29,20),21560)
        self.assertEqual([R["offsets"](t) for t in R["SCAN"]],[(-40,20),(-3,54),(-36,22)])
        for p in [("午",30,0), ("",0,0), ("卯",2,60)]:
            with self.assertRaises(ValueError):
                R["position"](*p)

    def test_independent_corners(self):
        for t in R["SCAN"]:
            for e in (F(1,2),1):
                self.assertEqual(minutes(t,-e,e,False),
                                 tuple(1440*x for x in R["C"]["bracket"](*R["offsets"](t),e)))
        with self.assertRaises(ValueError):
            minutes("芒种",-3,3)
        with self.assertRaises(ValueError):
            minutes("处暑",1,-1)

    def test_unit_and_round_trip(self):
        d=R["DELTA"]
        self.assertEqual(len(d),24)
        self.assertEqual([d[t] for t in ("立春","立夏","立秋","立冬","夏至","冬至","秋分")],
                         [-8,11,3,24,F(13,2),8,16])
        for name,shift in zip(R["SCAN"],(0,10,6),strict=True):
            self.assertEqual(minutes(name)[1]-shift,minutes(name,table=False)[1])
        self.assertEqual(R["summer"](),(151,684,680,676))

    def test_gaps(self):
        self.assertEqual(minutes("春分"),(936,960,984))
        self.assertEqual((900-minutes("处暑")[1])*60,F(360,29))
        self.assertLess(minutes("处暑",-F(1,2),F(1,2))[0],900)
        self.assertGreater(minutes("处暑",-F(1,2),F(1,2))[2],900)
        self.assertLess(minutes("处暑",0,1)[2],900)

    def test_mangzhong(self):
        a,m,b=minutes("芒种")
        self.assertTrue(60<a<m<b<180)
        self.assertEqual((a-60)*60,F(600,19))
        self.assertLess(minutes("芒种",table=False)[0],60)
        self.assertEqual(R["hms"](m),"01:25:47.4")

    def test_decisions(self):
        c=R["compare"]
        self.assertEqual(c("孙杨","春分"),("后","后"))
        self.assertEqual(c("远行","芒种"),("两可",))
        self.assertEqual(c("行人","处暑"),("前",))
        self.assertEqual(c("府试","处暑"),("后",))
