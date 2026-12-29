from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).parents[1] / "study/research/dun-competition-five-changes-2895-r1.py"))

class DunCompetition2895(unittest.TestCase):
    def test_full_census(self):
        a,s,v = M["verify"]()
        self.assertEqual(a["H0"]["both_support_and_control"],2568)
        self.assertEqual(a["H1"]["both_support_and_control"],2654)
        self.assertEqual(s,{"fixed":144,"cycle4":576})
        self.assertEqual(v,{"unique5":20,"one_empty_one_double":40})
    def test_all_hour_orbits(self):
        for t in range(12):
            self.assertEqual(sorted(len(M["orbit"](o,t)) for o in M["O"]),[1,4,4,4,4])
    def test_gui_fifth_is_not_recurrence(self):
        self.assertEqual(M["sequence"]("癸丑","辰",5),[8,4,6,0,8])
        self.assertEqual(M["targets"](9,8),"丑亥")
        self.assertEqual(M["targets"](9,2),"未")
        self.assertEqual(M["earth"]("癸酉","辰"),"戊")
        self.assertEqual(M["earth"]("甲戌","辰"),"庚")
    def test_void_cannot_resolve_every_day(self):
        self.assertEqual(M["voids"]("癸丑"),"寅卯")
        self.assertEqual(M["targets"](9,6),"卯")
        self.assertEqual(M["targets"](9,8),"丑亥")
        self.assertEqual(M["voids"]("甲子"),"戌亥")
        self.assertEqual(M["targets"](0,0),"子戌")
