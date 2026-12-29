from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/daquan-full-days-2871-r1.py"))


class DaysAndIntervals(unittest.TestCase):
    def test_different_witnesses(self):
        values = R["verify"]()
        self.assertEqual([v["equal"] for v in values["D"]], [[6,3,2],[5,3,3]])
        self.assertEqual([v["equal"] for v in values["HT"]], [[6,2,2],[4,3,3]])
        for name in ("D","HT"):
            for series in values[name]:
                for yes,maybe,no in series["clocks"].values():
                    self.assertEqual(yes+maybe+no,11)
                    self.assertGreater(no,0)

    def test_no_calendar_epoch(self):
        amounts = R["compare_plates"](R["read"]())
        for seq in R["labels"]():
            for version, count in amounts.items():
                rows = R["evaluate"](seq,count)
                self.assertEqual(rows[1]["ceil"],"yes" if version=="D" else "no")
                self.assertEqual(rows[7]["counted"],[-1,0,-2])
                self.assertEqual(rows[7]["ceil"],"no")
                self.assertEqual(rows[2]["floor"],"open")
                self.assertTrue(all(r["pair"] != "子亥" for r in rows))

    def test_no_silent_correction(self):
        d = R["read"]()
        d["T"]["days"][2] = d["H"]["readings"][2][-1] = 33
        with self.assertRaises(ValueError):
            R["verify"](d)
        d = R["read"]()
        d["horizontal"][0]["counts"][9] = 10
        with self.assertRaises(ValueError):
            R["verify"](d)
