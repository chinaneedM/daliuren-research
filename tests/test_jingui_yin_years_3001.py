import runpy
import unittest
from pathlib import Path

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/jingui-yin-years-3001-r1.py"))
label=R["label"]
data=R["INPUT"]


class JinguiYinYears(unittest.TestCase):
    def test_years(self):
        rows=list(map(R["row"],data))
        self.assertEqual([x[0] for x in rows],list(range(1374,1645,12)))
        self.assertEqual([x[3] for x in rows],[30,29,29,30,29,30,30,30,30,30,29,30,29,29,30,30,30,29,29,30,29,29,30])
        self.assertEqual([x[0] for x in rows if x[4]==29],[1602])
        self.assertEqual(R["candidates"](),[1602])
        self.assertEqual([x[0] for x in rows if abs(x[4]-29)<=1 and abs(x[5]-4)<=1],[1602])
        self.assertEqual(R["candidates"](18),[])
        self.assertEqual([x[0] for x in rows if R["residual_days"](x[0])],list(range(1506,1645,12)))

    def test_early(self):
        self.assertEqual(R["row"](data[7]),(1458,"庚申","庚寅",30,28,1,3))
        self.assertEqual(label(R["D"]["winter"](1458))[1],"丙戌")
        self.assertEqual(label(R["term"](1458,4))[1:],("丁亥","戌正二"))
        self.assertEqual(label(R["passage"](1458))[1:],("庚寅","酉正初"))
        self.assertEqual(R["row"]((1506,1,"辛卯",1,"辛酉"))[3:5],(30,9))

    def test_two_months(self):
        a,b=R["starts"](data[19])
        self.assertEqual([label(i)[:2] for i in (a,b)], [("1602-01-23","甲午"),("1602-02-22","甲子")])
        self.assertEqual([label(i+20)[1] for i in (a,b)],["甲寅","甲申"])
        self.assertEqual([int(R["term"](1602,i))-o+1 for i,o in enumerate((a,a,b,b),3)],[14,29,14,30])
        self.assertEqual(label(R["term"](1602,4)),("1602-02-20","壬戌","酉正二"))
        self.assertEqual(label(R["term"](1590,3))[1],"甲辰")
        self.assertEqual(R["compare_origins"](),[(34,"昴","酉"),(6,"昴","酉"),(4,"娄","戌"),(1,"室","亥")])

    def test_passages(self):
        self.assertEqual([label(R["passage"](1602,x)) for x in (None,12,13)],
                         [("1602-02-25","丁卯","申初一"),("1602-02-24","丙寅","子初四"),("1602-02-25","丁卯","子初二")])
        for y in range(1518,1645,12):
            self.assertEqual(R["passage"](y),R["A"]["annual"](y)["亥"])
        with self.assertRaises(ValueError):
            R["longitude"](1281)
        with self.assertRaises(ValueError):
            R["starts"]((1602,1,"甲午",1,"乙丑"))
