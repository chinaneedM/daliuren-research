from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/luanshou-2994-r1.py"))
A,B = M["group"](True),M["group"](False)


class Luanshou(unittest.TestCase):
    def test_geometry(self):
        self.assertEqual(len(M["Q"]["all_choices"]()),720)
        self.assertEqual((len(A),len(B),len(set(A)|set(B))),(12,12,21))
        self.assertEqual(set(A)&set(B),{"癸丑1","癸未7","甲申7"})
        for k in A:
            self.assertIn(k[:2]+str(1+(1-int(k[2:]))%12),B)

    def test_table_counts(self):
        for rows,counts in ((A,[(5,7,0),(5,7,0),(6,5,1)]),(B,[(6,6,0),(6,6,0),(7,4,1)])):
            for i,expected in enumerate(counts):
                self.assertEqual(tuple(map(len,M["tally"](rows,i).values())),expected)
        self.assertEqual(M["tally"](A,2)["missing"],["丁亥9"])
        self.assertEqual(M["tally"](B,2)["missing"],["辛巳8"])

    def test_shape_and_first(self):
        same=M["same_shape"]()
        self.assertEqual({r[0] for r in same},{"乙丑9","乙亥9","丁丑9","丁亥9","壬辰8","癸卯10"})
        self.assertEqual({r[0] for r in same if r[0] in A},{"丁亥9","壬辰8"})
        self.assertEqual(sum(x==d for _,_,d,t in same for x in t),17)
        self.assertFalse(any(a in t for _,a,_,t in same))

    def test_examples(self):
        self.assertEqual(A["己卯5"][-1],["未卯亥"]*3)
        self.assertEqual(A["庚午3"][-1],["寅子戌"]*2+["午辰寅"])
        self.assertEqual(B["庚午11"][-1],["申戌子"]*3)
        self.assertEqual(B["己卯9"][-1],["亥卯未"]*2+["未亥卯"])
        self.assertEqual(A["壬辰8"][-1],["寅未子"]*3)
        self.assertEqual(M["W"]["L"]["rotate"]("庚午","亥","酉"),"庚午11")
