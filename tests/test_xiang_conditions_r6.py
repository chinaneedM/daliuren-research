from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/xiang-conditions-check-r6.py"))


class XiangConditions(unittest.TestCase):
    def test_scope_of_filter(self):
        m = R["verify"]()["sides"]
        self.assertEqual([sum(x) for x in m], [9,4,3])
        self.assertEqual([sum(col) for col in zip(*m)], [6,10])

    def test_double_classification(self):
        a,b,c = R["verify"]()["figures"]
        self.assertEqual(c[2], (True,True,False,True))
        self.assertEqual([r[3] for r in (a,b,c)], [2,2,1])
        self.assertNotEqual(a[2][0], a[2][1])

    def test_repeated_branch_not_three_marks(self):
        d = R["data"]()
        d["examples"][2][5] = "六后六"
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_inverse_not_unique_before_screening(self):
        first, second = R["verify"]()["short_examples"]
        self.assertEqual([len(x[0]) for x in (first, second)], [1,2])
        self.assertEqual(second[1], "丁未3")
        self.assertNotEqual(second[1], R["verify"]()["figures"][1][0])
