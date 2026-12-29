import runpy
import unittest
from pathlib import Path

C = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/cuiyan-wonders-2889-r1.py"))


class CuiyanWonders(unittest.TestCase):
    def test_all_ledgers(self):
        totals=C["verify"]()
        self.assertEqual(totals["Y"],[720,4,0,4,7])
        self.assertEqual(totals["T"],[632,2,0,4,7])

    def test_variant_is_not_a_correction(self):
        d=C["data"]()
        d["readings"]["N110"]=d["readings"]["study"]
        with self.assertRaises(ValueError):
            C["verify"](d)

    def test_missing_and_distinct_branches(self):
        t=C["ledgers"]()["Y"].copy()
        t["己丑10"]="午戌□"
        t["壬申5"]="子申子"
        valid,rows=C["groups"](t)
        self.assertEqual((valid,len(rows[3])),(719,5))
        self.assertNotIn("壬申5",rows[3])

    def test_same_conditions_cannot_be_extended_to_sky(self):
        ex=C["data"]()["examples"]
        self.assertEqual(C["boundary"](ex),([2],[0,1]))
        self.assertFalse(C["single"]("癸未2"))
        self.assertFalse(C["single"]("乙未12"))
        self.assertEqual(C["pattern"]("壬辰5"),"克克贼生")
        self.assertEqual(C["pattern"]("壬申5"),"克克生贼")
