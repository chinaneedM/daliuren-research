"""Historical witness constraints only, independent of production chart code."""
from collections import Counter
from pathlib import Path
import runpy
import unittest

R = Path(__file__).resolve().parents[1] / "study" / "research"
H = runpy.run_path(str(R / "harvard-seven-2975-r1.py"))
N = runpy.run_path(str(R / "three-dun-and-nobles-2972-r1.py"))
HV, Z = H["HV"], H["Z"]
OLD = dict(H["alternatives"]())


class HarvardEleven(unittest.TestCase):
    def test_original_noble_anchors(self):
        # v11 pp.6,28,34; only legible anchor pairs are needed.
        for chart, anchors in zip(N["PANELS"], ("酉贵子玄", "丑贵寅后卯阴辰玄午虎申青",
                                                 "卯贵辰后巳阴酉空戌青"), strict=True):
            pairs = list(zip(anchors[::2], anchors[1::2], strict=True))
            self.assertTrue(all(chart[3][Z.index(z)] == lab for z,lab in pairs))
            options = [(p,d) for p in Z for d in (-1,1)
                       if all(N["placement"](p,d)[Z.index(z)] == lab for z,lab in pairs)]
            self.assertEqual(options, N["recover"](chart[3]))

    def test_five_landings(self):
        self.assertEqual("".join(N["palace"](z, "丑", "辰") for z in "丑巳卯酉未"), "辰申午子戌")
        self.assertEqual("".join(N["PANELS"][2][3][Z.index(z)] for z in "丑巳卯酉未"), "朱阴贵空常")

    def test_heaven(self):
        heaven = H["sky"](HV)
        self.assertEqual(len(heaven), 7)
        self.assertEqual({tuple(sorted(row)) for row in heaven}, {tuple(sorted("子寅辰午申"))})
        self.assertEqual(heaven[0], heaven[2])
        self.assertNotEqual(heaven[0], heaven[5])
        self.assertEqual(heaven[1], heaven[6])
        self.assertTrue(all(row[0] == Z[t] for t,row in enumerate(HV)))

    def test_branches_and_ambiguity(self):
        self.assertEqual([len(H["mismatch"](OLD[k])) for k in ("prose","diagram","appendix","M")],
                         [5, 3, 1, 3])
        self.assertEqual(H["mismatch"](OLD["appendix"]), (("寅",5,"子","午"),))
        self.assertEqual([H["sky"](rows)[2][-1] for rows in (HV,OLD["prose"],OLD["diagram"])],
                         ["辰", "戌", "申"])
        self.assertEqual([OLD[k][2][-1] for k in ("prose","diagram","appendix","M")], list("子戌子午"))

    def test_skip_rule(self):
        self.assertEqual(tuple(H["candidates"]((2,4,6,8))), OLD["M"])
        self.assertEqual(H["mismatch"](OLD["M"]), (("子",3,"寅","申"),("子",4,"辰","寅"),("子",5,"申","辰")))
        with self.assertRaises(ValueError):
            list(H["candidates"]((2,2,4,6)))

    def test_uniform_priority(self):
        scores = list(H["scores"]())
        self.assertEqual(len(set(p for n,m,p in scores)),24)
        self.assertEqual(Counter((n,m) for n,m,p in scores), {(3,1):6,(6,2):6,(7,2):6,(8,2):6})
        self.assertEqual({p[0] for n,m,p in scores if n == 3}, {2})
        for n,m,p in scores:
            sky = H["sky"](H["candidates"](p))
            self.assertEqual(sky[0],sky[5])
            self.assertEqual(sky[1],sky[6])
