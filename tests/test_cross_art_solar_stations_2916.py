from pathlib import Path
from fractions import Fraction
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/cross-art-solar-stations-2916-r1.py"))

class CrossArtSolarStations2916(unittest.TestCase):
    def test_replay(self):
        a=M["verify"]()
        self.assertEqual(a["wy_sm_day_equal"],10)
        self.assertEqual(a["sk_entry_match"],[6,11])
        self.assertEqual(a["ngj_entry_match"],[7,11])
    def test_phase_half_open(self):
        a=M["verify"]()
        d=M["read"]("cross-art-solar-stations-2916-r1.json")
        t=a["elapsed_shichen"]
        self.assertEqual(a["phase"]["wy"],{"intersection":[-5,-2],"max_overlap":12})
        for c in (-5,-4,Fraction(-5,2)):
            self.assertEqual([(x+c)//12 for x in t],d["wy_days"])
        self.assertNotEqual([(x-2)//12 for x in t],d["wy_days"])
        self.assertEqual(a["phase"]["sm"]["max_overlap"],10)
    def test_invalid_degree_not_imputed(self):
        a=M["verify"]()
        self.assertIsNone(a["distance_N"][8])
        self.assertIsNone(a["distance_N_plus_1"][8])
    def test_rate_intervals_are_empty(self):
        a=M["verify"]()
        for row in a["constant_rate"].values():
            self.assertGreater(Fraction(row["lower"]),Fraction(row["upper"]))
            self.assertEqual(row["max_overlap"],9)
