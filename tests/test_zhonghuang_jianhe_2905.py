from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhonghuang-jianhe-2905-r1.py"))

class ZhonghuangJianhe2905(unittest.TestCase):
    def test_census_and_case_vectors(self):
        c=M["verify"]()
        self.assertEqual(c["total"],103680)
        self.assertEqual((c["both"],c["only_first"],c["only_rebuild"]),(10080,0,0))
    def test_conjunction_difference_uses_mod_ten_not_mod_twelve(self):
        pair=M["pair"]
        self.assertTrue(pair(5,0))
        self.assertFalse(pair(0,7))
        self.assertTrue(pair(7,2))
    def test_rebuild_pair_identity_can_change(self):
        pair=M["pair"]
        self.assertTrue(pair(2,7))
        self.assertTrue(pair(0,5))
        self.assertNotEqual((2,7),(0,5))
    def test_same_branch_cross_layer_never_conjoins(self):
        for a in range(10):
            for o in range(0,10,2):
                self.assertFalse(M["pair"](a,(a+o)%10))
