from pathlib import Path
import runpy
import unittest

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/gengyin-charts-3004-r1.py"))
C=R["CASES"]
F=R["F"]
day=R["day"]


class GengyinCharts(unittest.TestCase):
    def test_inversion(self):
        self.assertEqual("".join(R["invert"](case)[1] for case in C.values()),"戌酉申申申未未午巳卯卯")
        for name,case in C.items():
            key,g,t,seq=R["invert"](case)
            via=R["transmission_only"](case)
            self.assertEqual(via,("","","戌") if name=="孙杨" else (g,)*3)
            self.assertEqual(t,("亥酉未","亥酉未","丑亥酉") if name=="孙杨" else (seq,)*3)
            self.assertEqual(R["L"]["rotate"](case[1],g,case[2]),key)

    def test_lunar_and_solar(self):
        d=R["dates"]
        self.assertEqual(d(4,"甲寅"),([],[day(5,2)]))
        self.assertEqual(d(5,"甲寅"),([day(5,2)],[]))
        self.assertEqual(d(4,"乙酉"),([day(4,2)],[]))
        self.assertEqual(d(5,"乙酉"),([],[day(6,3)]))
        self.assertEqual(d(5,"甲申"),([],[day(6,2)]))
        self.assertEqual(d(7,"甲申"),([],[day(8,3)]))
        self.assertEqual(d(5,"庚申"),([day(5,8)],[day(5,8)]))
        self.assertEqual([R["label"](day(5,8)+n)[1] for n in (-6,14,15)],["甲寅","甲戌","乙亥"])
        self.assertEqual(d(10,"辛巳"),([day(10,1)],[]))

    def test_double_hour(self):
        self.assertEqual(R["models"](day(5,2),"卯"),[("申","申","酉","未")])
        self.assertEqual(R["models"](day(1,20),"未"),[("亥","亥","子","亥")])
        self.assertEqual(R["models"](day(7,26),"巳"),[("午","巳","午","巳")])
        self.assertEqual(R["models"](day(10,1),"午"),[("卯","卯","辰","寅")])
        self.assertEqual(R["models"](day(6,3),"寅")[0][2],"申")
        self.assertEqual(R["models"](day(6,3),"亥")[0][2],"申未")
        self.assertEqual(R["models"](day(4,2),"巳")[0][2],"酉")
        self.assertEqual([x[0] for x in R["models"](day(2,20),"子")],["亥戌","戌"])

    def test_exclusions(self):
        solve=R["solutions"]
        self.assertEqual(solve(("行人",)),["甲","丙"])
        self.assertEqual(solve(("日食",)),["甲","乙"])
        self.assertEqual(solve(),["甲"])
        self.assertEqual(solve(("失马",)),["甲","乙","丙"])
        with self.assertRaises(ValueError):
            solve(("孙杨",))
        self.assertEqual([sum(c) for c in zip(*(x for _,x in R["compare_except_zi"]()),strict=True)],
                         [10,9,5,0])

    def test_relaxation(self):
        bounds=R["changepoint"]
        self.assertEqual(bounds("行人",R["MEAN"])[0]*24,F("8.1"))
        self.assertEqual(24*(day(2,21)-R["MEAN"][1]),F("-20.475"))
        gap=24*(bounds("行人",R["OLD"])[0]-bounds("日食",R["OLD"])[1])
        self.assertTrue(F("8.93")<gap<F("8.94"))
        self.assertEqual(R["bracket"](-36,22),(F(35,58),F(36,58),F(37,58)))
        self.assertTrue(R["bracket"](-40,20)[-1]<F(23,24))
        self.assertTrue(R["bracket"](-3,54)[0]<F(1,24)<R["bracket"](-3,54)[-1])
        with self.assertRaises(ValueError):
            R["bracket"](-1,58)

    def test_middle_general(self):
        recover=R["W"]["recover"]
        self.assertEqual(recover("子蛇 戌六"),[("丑",-1)])
        self.assertEqual(recover("未空 子蛇"),[("丑",-1)])
        self.assertEqual(recover("子蛇 巳常 戌六"),[("丑",-1)])
        self.assertFalse(recover("子蛇 巳虎 戌六"))
