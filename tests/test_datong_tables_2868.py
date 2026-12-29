from decimal import Decimal
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/datong-tables-2868-r1.py"))


class TwoTables(unittest.TestCase):
    def test_lookup_counts(self):
        self.assertEqual(R["verify"](), {"lookups": 84, "distinct": 33,
                                        "discrepancies": ["戌申子","亥戌卯丑"]})

    def test_raw_and_strict(self):
        d = R["read"]()
        self.assertEqual(R["audit"](d,"summer",True)["step"]["indeterminate"],
                         [16,17,23,24,26,27])
        self.assertEqual(R["audit"](d,"winter")["step"]["indeterminate"], [11])
        for s, i, field, value in [("winter",11,"add","455.5093"),
                                   ("summer",27,"acc","11486.3859"),
                                   ("winter",64,"add","157.2889"),
                                   ("summer",94,"day","九十四日")]:
            d = R["read"]()
            d[s][i][field] = value
            with self.assertRaises(ValueError):
                R["verify"](d)

    def test_reverse_index_and_duplicate(self):
        r = {a["branch"]: a for a in R["degree_test"](R["read"]())}
        self.assertEqual([r[b]["index"] for b in "戌申"], [83,19])
        self.assertEqual(r["申"]["rate"], Decimal(".96022107"))
        self.assertEqual(r["戌"]["from_acc"], Decimal("1.32004005"))
        self.assertEqual(r["卯"]["from_mansion"], Decimal("41.7986995"))
        self.assertEqual(r["寅"]["from_mansion"], Decimal("71.7807695"))
        self.assertEqual(r["寅"]["degree_gap"], 0)
        d = R["read"]()
        d["printed"][8]["acc"] = "41.7986995"
        with self.assertRaises(ValueError):
            R["verify"](d)
