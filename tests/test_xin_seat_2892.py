"""Finite candidate comparison; raw readings remain separate."""
from pathlib import Path
import runpy
import unittest

A = runpy.run_path(str(Path(__file__).parents[1] / "study/research/xin-seat-2892-r1.py"))

class XinSeat2892(unittest.TestCase):
    def test_census(self):
        counts, rows, books = A["audit"]()
        self.assertEqual(counts, {"same":18,"different":9,"only_xu":10,
                                  "only_chou":10,"neither":13})
        self.assertEqual(sum(counts.values()),60)
        self.assertEqual({k:v[:2] for k,v in rows.items()},{
            "辛丑8":("卯申丑","亥辰酉"),
            "辛卯6":("戌巳子","卯戌巳"),
            "辛卯8":("卯申丑","亥辰酉"),
            "辛巳5":("午寅戌","巳丑酉"),
            "辛酉9":("寅午戌","酉丑巳"),
            "辛酉11":("丑卯巳","卯巳未"),
            "辛亥6":("午丑申","卯戌巳"),
            "辛亥8":("卯申丑","亥辰酉"),
            "辛亥12":("丑寅卯","寅卯辰")})
        self.assertEqual(books,{"K":(6,6,0,0),"T":(6,6,0,0),
                                "D":(9,9,0,0),"F":(6,6,0,0)})

    def test_held_out_common_case(self):
        self.assertEqual(A["triple"]("酉","戌",1)[2],"亥子丑")
        self.assertEqual(A["triple"]("酉","丑",1)[2],"亥子丑")
        self.assertNotEqual(A["triple"]("酉","戌",1)[0],
                            A["triple"]("酉","丑",1)[0])

    def test_nonbranch_not_imputed(self):
        _, rows, _ = A["audit"]()
        for key in ("辛丑8","辛卯8","辛亥8"):
            a,c,raw = rows[key]
            self.assertEqual(raw[0],"卯辛丑")
            self.assertEqual(raw[1],"卯辛丑")
            self.assertEqual(raw[2],"卯申丑")
            self.assertEqual(raw[3],"□□□")

if __name__ == "__main__":
    unittest.main()
