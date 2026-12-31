import runpy
import unittest
from fractions import Fraction as F
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' / 'branch-relations-3020-r1.py'))


class BranchRelations3020Tests(unittest.TestCase):
    def test_named_relations_and_composition(self):
        self.assertEqual(len(M['check']()), 12)

    def test_solar_boundaries(self):
        p = M['phase']
        z = M['Z']
        names = lambda a: ''.join(z[x] for x in p(a))
        self.assertEqual(names(F(345)-F(1,100)), '寅亥')
        self.assertEqual(names(345), '卯亥')
        self.assertEqual(names(F(360)-F(1,100)), '卯亥')
        self.assertEqual(names(0), '卯戌')
        self.assertEqual(names(285), '丑丑')
        self.assertEqual(names(300), '丑子')
        self.assertEqual(names(105), '未未')
        self.assertEqual(names(120), '未午')

    def test_month_pair_not_date_invariant(self):
        rows = list(M['phase_rows']())
        self.assertEqual(sum(g0==M['he'](b) for b,g0,g1 in rows),0)
        self.assertEqual(sum(g1==M['he'](b) for b,g0,g1 in rows),12)
        self.assertEqual(sum(g0==b for b,g0,g1 in rows),2)
        self.assertEqual(sum(g0==M['chong'](b) for b,g0,g1 in rows),2)

    def test_rotation_does_not_determine_absolute_anchor(self):
        for k in range(12):
            for x in range(12):
                self.assertEqual((M['he']((x-k)%12)+k)%12, (1+2*k-x)%12)


if __name__ == '__main__':
    unittest.main()
