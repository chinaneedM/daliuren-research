from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhu-rate-prefix-2933-r1.py"))
class ZhuRatePrefix2933(unittest.TestCase):
    def test_frozen_prefix_and_coverage(self):
        v=M["verify"]()
        self.assertEqual(v["prefix"]["shared_rate"],8)
        self.assertEqual(v["prefix"]["adjacent_closure"],22)
        self.assertEqual(v["legacy"],dict(pairs=13,affected=0))
    def test_initial_origin_not_misrepresented_as_printed_zero(self):
        self.assertIsNone(M["read"]("zhu-rate-prefix-2933-r1.json")["rows"][0]["redAccum"])
    def test_partial_evidence_not_complete_rate_coverage(self):
        self.assertEqual(M["coverage"](1594,7)["bounds"],"")
        self.assertEqual(M["coverage"](1594,22)["bounds"],"戌未丑")
        self.assertEqual(M["coverage"](1666,22)["widths"],"壁轸")
