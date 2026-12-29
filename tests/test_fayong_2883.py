from pathlib import Path
import runpy
import unittest

F = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/fayong-2883-r1.py"))


class DistinctRoles(unittest.TestCase):
    def test_separate_year_and_month(self):
        self.assertEqual(F["verify"](), ("戊寅8","戌卯未子","子巳戌"))

    def test_swap(self):
        c = F["data"]()
        c["control"].update(first="戌", end="子")
        with self.assertRaises(ValueError):
            F["verify"](c)

    def test_line_boundaries_and_variants(self):
        lines = [f"L{i}: " for i in range(629)]
        lines[2] += "發用或入𫝊"
        lines[3] += "中𫝊一二三四五發用發用"
        lines[4] += "末傳"
        lines[7] += "發用一二三四五六末傳"
        self.assertEqual(F["audit"](lines), ([[2,1],[3,2],[7,1]], [3], [2]))
        with self.assertRaises(ValueError):
            F["audit"](lines[:-1])
        lines[2] = lines[3]
        with self.assertRaises(ValueError):
            F["audit"](lines)

    def test_wrong_concordance(self):
        c = F["data"]()
        c["counts"][0][1] += 1
        with self.assertRaises(ValueError):
            F["verify"](c)
