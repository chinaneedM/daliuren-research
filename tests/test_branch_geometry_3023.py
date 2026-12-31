import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'/'research'
B=runpy.run_path(str(ROOT/'branch-geometry-3023-r1.py'))
V=runpy.run_path(str(ROOT/'venus-mars-234-3022-r1.py'))

class BranchGeometry3023Tests(unittest.TestCase):
    def test_text_mapping(self):
        self.assertEqual(''.join(B['check']()[c] for c in B['Z']),B['CANONICAL'])
    def test_anchors_required(self):
        self.assertEqual(sum(n==12 for _,n in B['alternatives']()),1)
        self.assertEqual(max(n for _,_,n in B['affine_matches']()),4)
    def test_qin_full_vs_partial(self):
        full=dict(enumerate(B['QIN'],1))
        self.assertEqual(B['qin_models'](full),[(4,11)])
        self.assertEqual(B['qin_models']({m:full[m] for m in B['QIN_FOUR']}),[(4,3),(4,7),(4,11)])
    def test_calendar_and_angular_separation(self):
        self.assertEqual(V['day_name'](2451551.0),'甲子')
        self.assertEqual(V['day_name'](1806605.0),'戊午')
        self.assertEqual(V['day_name'](1806606.0),'己未')
        self.assertAlmostEqual(V['sep']((0,0),(90,0)),90)
        self.assertAlmostEqual(V['sep']((10,20),(10,20)),0,places=5)

if __name__=='__main__':
    unittest.main()
