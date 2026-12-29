from pathlib import Path
from fractions import Fraction as F
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/rate-table-closure-2935-r1.py"))
class RateTableClosure2935(unittest.TestCase):
    def test_exact_branch_replay(self):
        d=M["verify"]()
        self.assertEqual((d["whole_segments"],d["old_nonclosing"],d["new_nonclosing"]),(91,1,0))
        self.assertEqual((d["years"],d["affected"],d["older_cases"]),(145,0,6))
        self.assertEqual((d["best"],d["max_total"]),([1666],39))
    def test_last_partial_segment(self):
        e=M["read"]("equatorial-station-2923-r1.json")
        R=list(map(F,e["R"]));r=list(map(F,e["rate"]))
        self.assertEqual(M["endpoint"](R,r,F("365.25")),(F(0),F(0)))
        self.assertEqual(M["endpoint"](R,r,F("365.2575")),(F(93,625000),F(31,191800)))
    def test_recorded_value_and_branch_not_silent_overwrite(self):
        d=M["read"]("equatorial-station-2923-r1.json")
        self.assertEqual(F(d["rate"][84]),F(".9233"))
        self.assertEqual(F(d["R"][85])-F(d["R"][84]),F(".9228"))
