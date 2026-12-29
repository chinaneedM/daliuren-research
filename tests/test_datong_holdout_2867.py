from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/datong-holdout-2867-r1.py"))


class Wdl108(unittest.TestCase):
    def test_paired_labels(self):
        value = R["verify"]()
        self.assertEqual(value["annual"], [12, 12, 9])
        self.assertEqual(value["quarter_hour"], [12, 12, 9])
        self.assertEqual(value["no_reverse"], [8, 6, 5])

    def test_year_and_exclusions(self):
        rows = R["compare"](R["read"]())
        self.assertEqual([r["winter_year"] for r in rows], [1524]*10 + [1525]*2)
        self.assertEqual([r["month"] for r in rows if r["fine_ok"] is None], [1,8,10])

    def test_invented_details(self):
        for i, key, value in [(0,"ke","三"), (7,"ke","二"), (9,"ke","三"),
                              (3,"days",29), (8,"first","乙丑"), (11,"hour","亥初")]:
            with self.subTest(month=i+1, field=key):
                d = R["read"]()
                d["readings"][i][key] = value
                with self.assertRaises(ValueError):
                    R["verify"](d)
