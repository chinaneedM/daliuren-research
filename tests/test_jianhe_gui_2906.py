from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/jianhe-gui-2906-r1.py"))

class JianheGui2906(unittest.TestCase):
    def test_all_ordered_pairs(self):
        self.assertEqual(M["verify"](),dict(none=70,one=20,both=10,both_reversed_to_none=10))
    def test_source_direction_controls(self):
        self.assertEqual(M["relations"]("庚乙","丙辛"),[True,True])
        self.assertEqual(M["relations"]("庚乙","辛丙"),[False,False])
        self.assertEqual(M["relations"]("癸戊","己甲"),[True,True])
    def test_not_all_conjunction_pairs_double_attack(self):
        self.assertEqual(M["relations"]("甲己","己甲"),[False,True])
