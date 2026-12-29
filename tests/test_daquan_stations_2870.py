from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/daquan-stations-2870-r1.py"))


class DaquanStations(unittest.TestCase):
    def test_reference_years(self):
        result = R["verify"]()
        self.assertEqual(sum(result["histogram"].values()),200)
        self.assertEqual(result["within_one_for_odd"], [1636,1640,1644,1648])
        self.assertEqual(R["survey"](R["read"](),1)["exact10"], [])

    def test_phase_and_counting(self):
        d = R["read"]()
        self.assertEqual(R["survey"](d,-1)["exact10"], [1570])
        self.assertEqual(R["consistency"](d,True)[3], 6)
        self.assertEqual(R["consistency"](d,False)[3], 1)
        self.assertEqual(sum(R["arcs"](d)),365)
        self.assertEqual(sum(r[6] for r in d["table"]),366)
        self.assertEqual(sum(R["annual_intervals"](d,1644)),365)

    def test_cannot_replace_table_by_song(self):
        for i,j,v in [(0,5,2),(2,5,2),(8,6,32),(9,3,False),(3,2,5)]:
            d = R["read"]()
            d["table"][i][j] = v
            with self.assertRaises(ValueError):
                R["verify"](d)

    def test_incompatible_equal_offsets(self):
        rows = R["read"]()["table"]
        maximum = int(R["Q"]["YEAR"]/6)+1
        for i in (5,8):
            self.assertEqual(rows[i][2], rows[i+2][2])
            self.assertGreater(rows[i][6]+rows[i+1][6], maximum)

    def test_days_are_not_hours(self):
        d = R["read"]()
        self.assertEqual(sum(delta == 0 for a,b,c,delta in R["compare_year"](d,1599)),3)
        self.assertFalse(any(delta == 0 for a,b,c,delta in R["external"](d)))
