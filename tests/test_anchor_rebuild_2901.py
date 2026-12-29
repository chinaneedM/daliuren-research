from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/anchor-rebuild-2901-r1.py"))
class AnchorRebuild2901(unittest.TestCase):
    def test_census(self):
        a,b=M["verify"]()
        self.assertEqual((a["fixedSkip"],a["virtualSkip"]),(25,18))
        self.assertEqual((b["H0_match"],b["H1_match"]),(3,9))
    def test_different_nonzero_hours(self):
        self.assertEqual(M["rebuild"]("甲子","申","未"),("辛","辛","丁"))
        self.assertEqual(M["rebuild"]("丙子","午","未"),("乙","己","辛"))
        self.assertEqual(M["rebuild"]("戊戌","未","子"),("壬","庚","甲"))
    def test_controls_do_not_discriminate(self):
        for q in M["B"]:
            a,b,c=M["rebuild"]("己巳","巳",q)
            self.assertEqual(b,c)
    def test_day_variant_not_decided_by_stems(self):
        self.assertEqual(M["rebuild"]("丁酉","酉","酉"),M["rebuild"]("丁亥","酉","酉"))
        self.assertNotEqual(M["upper_ding"]("丁酉"),M["upper_ding"]("丁亥"))
