from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).parents[1] / "study/research/three-dun-2893-r1.py"))

class ThreeDun2893(unittest.TestCase):
    def test_census(self):
        self.assertEqual(M["verify"](),({"same":600,"extension":120,"different":0},
            {"equal":180,"different":540},{"equal":2160,"different":6480}))
    def test_empty_is_not_extended_stem(self):
        for d in ("甲子","庚午","癸酉"):
            self.assertIsNone(M["earth"](d,"戌"))
            self.assertEqual(M["earth"](d,"戌",True),"甲")
            self.assertEqual(M["earth"](d,"亥",True),"乙")
    def test_source_anomaly_retained(self):
        self.assertEqual(M["earth"]("甲申","寅",True),"庚")
        self.assertEqual(M["earth"]("甲申","亥",True),"丁")
    def test_coordinate_and_non_zi(self):
        self.assertEqual(M["earth_under_heaven"]("酉","亥","子"),"戌")
        self.assertEqual(M["general_at"]("子","酉",-1),"玄武")
        self.assertEqual(M["general_at"](M["heaven_on_earth"]("子","亥","子"),"酉",-1),"太阴")
        self.assertEqual(M["human"]("丙子","子","酉"),"辛")
        self.assertEqual(M["human"]("丙子","子","酉",True),"辛")
        self.assertNotEqual(M["human"]("丙子","丑","酉"),M["human"]("丙子","丑","酉",True))
