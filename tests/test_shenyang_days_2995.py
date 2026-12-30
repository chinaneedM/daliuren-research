from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/shenyang-days-2995-r1.py"))
Q,R = M["QING"],M["PRINT"]
step,start = M["step"],M["start"]


class ShenyangDays(unittest.TestCase):
    def test_two_official_sequences(self):
        self.assertEqual([step(d,1-n) for n,d in M["JOSEON"]],list(Q[:-1]))
        self.assertEqual(M["lengths"](Q),[30,29,29,30,29,30])
        self.assertEqual([step(Q[4],n) for n in [8,14]],["丙戌","壬辰"])

    def test_offset(self):
        self.assertEqual(M["offsets"](Q,R),[10]*6+[0])
        self.assertEqual(M["offsets"](Q[4:],M["MS"]),[10,10,0])
        self.assertEqual({i:n for i,n in M["fit"](Q,R).items() if n},{0:1,10:32})
        with self.assertRaises(ValueError):
            start({1:"戊子",15:"壬辰"})

    def test_break(self):
        self.assertEqual(M["lengths"](list(map(start,R))),[30,29,29,30,29,20])
        self.assertEqual(step(R[5][30],1),"丁亥")
        self.assertEqual(step(R[5][30],-9),R[6][1])
        self.assertEqual(step(Q[5],29),"丙子")
        self.assertEqual(step(Q[5],30),"丁丑")

    def test_different_year(self):
        self.assertEqual([step("癸酉",i) for i in [16,18,29]],["己丑","辛卯","壬寅"])
        self.assertEqual([step("壬寅",i) for i in [11,13,17,29]],["癸丑","乙卯","己未","辛未"])
        self.assertEqual(step("辛未",7),"戊寅")

    def test_earlier_join(self):
        rows=M["EARLY"]
        self.assertEqual(M["offsets"](("壬子","壬子","壬午","壬午"),rows),[0,1,1,10])
        self.assertEqual(step("辛未",1),"壬申")
        self.assertEqual([M["diff"](rows[2][n],rows[3][n]) for n in [6,7]],[9,9])
        self.assertEqual(step("壬午",5),"丁亥")
        self.assertEqual(step("壬午",6),"戊子")
