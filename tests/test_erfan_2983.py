from pathlib import Path
import runpy
import unittest

E = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/erfan-2983-r1.py"))
t, f, c = E["tables"]()
g = E["groups"](t)
r = E["checks"]()


class TwoAfflictions(unittest.TestCase):
    def test_ground(self):
        below = E["below"]
        self.assertEqual([(j,below("辰",j)) for j in range(1,13) if below("辰",j) in "丑未"],
                         [(4,"未"),(10,"丑")])
        self.assertEqual([below("午",j) for j in (4,10)], ["酉","卯"])
        for top, j in [("辰",0),("卯",13),("甲",1)]:
            with self.assertRaises(ValueError):
                below(top,j)

    def test_independent_tables(self):
        for s in [t, f, c, E["replay"]()]:
            self.assertEqual(len(s),720)
            self.assertEqual(E["groups"](s),g)
        keys = [d+str(j) for j in (4,10) for d in E["DAYS"]]
        self.assertEqual([k for k in keys if t[k]!=f[k]],["甲辰10"])
        self.assertEqual([k for k in keys if t[k]!=c[k]],["甲寅4"])
        self.assertEqual([len(g[b]) for b in E["ORDER"]], [8,13,3,7])

    def test_summer(self):
        days = E["MS"]["午"].split()
        self.assertEqual(len(set(days)),11)
        self.assertEqual(g["午"],list(zip(days,[4]*8+[10]*5)))
        self.assertEqual([t[d+str(j)] for d,j in g["午"]],
                         ["午卯子"]*8+["午戌辰","午戌寅","午戌辰","午酉子","午酉子"])
        self.assertEqual(set(days[:8]) & set(days[8:]),{"庚子","壬子"})

    def test_winter_and_autumn(self):
        self.assertEqual(g["子"][-1],("丁酉",10))
        self.assertEqual(r["early"]["子"],(6,5,["丁酉"],["己丑"]))
        self.assertEqual(r["ms"]["子"],(7,7,[],[]))
        self.assertEqual(r["ms"]["卯"],(3,2,["己卯"],["己酉"]))
        self.assertEqual(r["early"]["卯"],(3,3,[],[]))

    def test_separate_direction_and_dipper(self):
        self.assertEqual([sum(y[1] for y in x.values()) for x in r.values()], [24,30,22,27,28])
        self.assertEqual(r["named"]["卯"][1],0)
        self.assertEqual(r["no_dipper"]["卯"][2],["戊子"])
        self.assertEqual(r["both"]["卯"],(6,3,["癸酉","乙酉","丁酉"],[]))
        self.assertEqual(r["both"]["子"],(7,6,["丙子"],["丙午"]))

    def test_calendar_overlap(self):
        lhs, rhs = (set(E["LATE"][b].split()) for b in "午酉")
        self.assertEqual(lhs & rhs, {"己卯"})
        self.assertEqual(r["both"]["午"],(12,11,["己卯"],[]))
        self.assertEqual([t["己卯"+str(j)] for j in [4,10]],["子酉午","酉子卯"])
        self.assertEqual(E["Q"]["analyze"]("己卯10")["lessons"][2:],["午卯","酉午"])
