from fractions import Fraction as F
from pathlib import Path
import runpy
import unittest

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/xinwei-3012-r1.py"))
C=R["C"]
M,N=R["FIRST"],R["FIFTH"]


class Xinwei(unittest.TestCase):
    def test_titles(self):
        self.assertEqual([R["sex"](n) for n in (M,N-1,N,N+1,N+2)],["甲辰","癸酉","甲戌","乙亥","丙子"])
        self.assertEqual(R["days"]("丙子",(M,N)),())
        self.assertEqual(R["days"]("丙子",(N,N+29)),(N+2,))
        self.assertEqual([R["find"](n)[:3] for n in R["INK"]],
                         [(M+15,(4,16),"己未8"),(M+19,(4,20),"癸亥10"),(N+2,(5,3),"丙子1")])

    def test_term_dates(self):
        self.assertEqual([int(R["W0"]+i*R["STEP"]) for i in (9,10,11)],[M+6,M+22,N+7])
        self.assertLess(M+20,N+2)
        self.assertLess(N+3,N+6)
        self.assertEqual([t[-1] for t in R["matching"]()],["申申酉酉酉","申申酉酉酉","未申申申酉"])

    def test_pair(self):
        self.assertEqual(list(R["alternatives"]()),
                         [("酉","丙子1","巳丙 巳巳 子子 子子",("巳申寅",)*3,"酉"),
                          ("申","丙子2","辰丙 卯辰 亥子 戌亥",("戌酉申",)*3,"申"),
                          ("未","丙子3","卯丙 丑卯 戌子 申戌",("丑亥酉",)*3,"未")])
        self.assertEqual(C["invert"](((4,),"丙子","酉","辰丙 卯辰 亥子 戌亥","戌酉申"))[1],"申")
        self.assertEqual([R["find"](p)[4] for p in R["INK"]],[("子",-1),("巳",1),("酉",-1)])

    def test_boundary(self):
        a,b,c,d=R["bound"]()
        self.assertEqual(R["PASS"]["申"],N+2+(F("6.8805")-a)/b)
        self.assertTrue(F("7.2069")<c<F("7.2070")<F("7.2869")<d<F("7.2870"))
        for _,_,lo,hi in R["delays"]():
            self.assertGreater(lo,5)
            self.assertEqual(hi-lo,2)
        self.assertEqual(R["A"]["label"](R["PASS"]["申"]),("1631-06-02","丙子","辰正三"))

    def test_uniform_delay(self):
        x,y=R["translation"]()
        self.assertEqual(x[1],F("254.135"))
        self.assertTrue(F("8.157")<y[1]<F("8.158")<24<y[2])
        self.assertLess(24,x[1])
        self.assertEqual(y[1],next(R["delays"]())[2])

    def test_hour_and_xun(self):
        g="甲乙丙丁戊己庚辛壬癸"
        for gz,h,*_ in R["INK"].values():
            self.assertEqual(g[(2*g.index(gz[0])+R["Z"].index(h[1]))%10],h[0])
        strip=R["W"]["N"]["window"](R["Z"].index("戌"))
        self.assertEqual("".join(strip[R["Z"].index(b)] for b in "巳申寅"),"辛·戊")
