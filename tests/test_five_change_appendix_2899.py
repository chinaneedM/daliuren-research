from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/five-change-appendix-2899-r1.py"))

class FiveChangeAppendix2899(unittest.TestCase):
    def test_census(self):
        c=M["verify"]()
        self.assertEqual((c["appendix_prose_rows"],c["appendix_figure_rows"]),(6,5))
        self.assertEqual((c["skip_origin_rows"],c["skip_origin_positions"]),(5,31))
        self.assertEqual(c["valid_initial_day_in_first_fixed_table"],12)
    def test_skip_stops_and_has_explicit_trace(self):
        out,tr,targets=M["sequence"](9,4)
        self.assertEqual(out,"壬戊庚甲丙")
        self.assertEqual(tr[-1],("庚","戊"))
        self.assertEqual(targets,["丑亥","巳","卯","酉","未"])
    def test_two_counterexamples_kept(self):
        self.assertEqual(M["sequence"](0,0)[0],"甲戊壬庚丙")
        self.assertNotEqual(M["sequence"](0,0)[0],"甲戊丙壬庚")
        self.assertNotEqual(M["sequence"](0,2)[0],"甲戊丙壬甲")
    def test_branch_coordinate_and_first_table_limits(self):
        self.assertEqual(M["shift"]("子午申寅戌",2),"寅申戌辰子")
        self.assertNotIn("寅",M["targets"](0,M["origin"](0)))
