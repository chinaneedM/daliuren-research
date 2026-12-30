import runpy
import unittest
from datetime import date
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/gengyin-2980-r1.py"))
day, name = M["day"], M["name"]
trials = list(M["trials"]())


class GengyinCalendar(unittest.TestCase):
    def test_year(self):
        self.assertEqual(M["check"](),354)
        self.assertEqual(sum(m[1]==30 for m in M["MONTHS"]),6)
        self.assertEqual(day(1,1),date(1650,2,1).toordinal())
        self.assertEqual(day(12,29),date(1651,1,20).toordinal())
        self.assertEqual([name(i) for i in (0,51,60)], ["甲子","乙卯","甲子"])
        for bad in ((0,1),(4,30),(13,1),(2,31),(2,0)):
            with self.assertRaises(ValueError):
                day(*bad)

    def test_shuo_and_daily_checks(self):
        self.assertEqual(day(4,1)-day(2,1),60)
        self.assertEqual(day(3,1),date(1650,4,1).toordinal())
        self.assertEqual(day(2,20),date(1650,3,21).toordinal())
        self.assertEqual([M["D"]["label"](day(2,d))[1] for d in (1,4,6,19,20,21)],
                         ["甲申","丁亥","己丑","壬寅","癸卯","甲辰"])
        self.assertEqual([M["D"]["label"](day(m,d))[1] for m,d in [(5,23),(6,9)]],["乙亥","辛卯"])

    def test_constant_step(self):
        records = list(M["compare"]())
        self.assertEqual([r[-1] for r in records],
                         [2,2,2,2,3,2,2,1,0,1,0,-1,-2,-1,-2,-2,-2,-2,-1,-1,-1,0,1,1])
        self.assertEqual([r[0] for r in records if not r[-1]], ["芒种","小暑","冬至"])
        self.assertEqual([records[i][6] for i in (2,3)],["己丑","甲辰"])

    def test_between_labels(self):
        self.assertEqual([(r[0],r[-1][0][1]) for r in trials if r[-1]],
                         [("雨水","癸酉"),("春分","癸卯"),("谷雨","甲戌"),("秋分","戊申"),("霜降","戊寅")])
        self.assertEqual("".join(r[1] for r in trials),"亥戌酉申未午巳辰卯寅丑子")
        self.assertEqual([r[5] for r in trials],[7,10,12,12,10,8,9,10,12,11,9,7])
        self.assertEqual(trials[1][2:5],("1650-03-20","1650-03-22","1650-03-30"))

    def test_do_not_break_boundary_ties(self):
        at = M["at_date"]
        self.assertEqual([at(day(2,d)) for d in (18,19,20,21,22,29,30)],
                         [("亥","亥","亥"),("亥戌","亥","亥"),("戌","亥","亥"),
                          ("戌","亥戌","亥"),("戌","戌","亥"),("戌","戌","亥戌"),("戌","戌","戌")])
        with self.assertRaises(ValueError):
            at(day(1,1)-1)

    def test_later_in_year_reverses_direction(self):
        self.assertEqual(M["at_date"](day(8,27)), ("巳","辰","巳"))
        self.assertEqual(M["at_date"](day(9,27)), ("辰","卯","辰"))
