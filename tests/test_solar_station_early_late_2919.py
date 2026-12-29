from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/solar-station-early-late-2919-r1.py"))
class SolarStationEarlyLate2919(unittest.TestCase):
    def test_replay(self):
        a=M["verify"]()
        self.assertEqual(len(a),9)
        self.assertEqual(a["W-A"]["best_free_phase"],10)
    def test_open_endpoint(self):
        a=M["contrast"]([0,0],[2,4])
        self.assertEqual(a["common_floor_shift_open_interval"],[3,3])
        self.assertEqual(a["best_free_phase"],1)
    def test_adjacent_differences_allow_fractional_shift(self):
        a=M["contrast"]([0,0],[2,3])
        self.assertEqual(a["common_floor_shift_open_interval"],[2,3])
        self.assertEqual(a["best_free_phase"],2)
