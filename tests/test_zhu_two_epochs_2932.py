from pathlib import Path
import runpy
import unittest
from fractions import Fraction as F
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhu-two-epochs-2932-r1.py"))
class ZhuTwoEpochs2932(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(M["verify"](),dict(quarter_count=292,day_diff=0,ke_diff=23))
    def test_winter_1594_and_epoch_difference(self):
        self.assertEqual(M["row"](1594)[4],F(".000677125"))
        self.assertEqual(M["row"](1666)[4]-M["row"](1594)[4],F(".000162"))
    def test_same_day_different_ke(self):
        self.assertEqual(M["labels"](1637,2),(("丁卯",89),("丁卯",90)))
