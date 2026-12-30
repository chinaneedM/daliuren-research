from pathlib import Path
import runpy
import unittest


R=runpy.run_path(str(Path(__file__).resolve().parents[1] /
                     'study/research/guanyue-duplicates-2952-r1.py'))


class GuanyueLeaves(unittest.TestCase):
    def test_landmark_alignment_and_seams(self):
        self.assertEqual(R['repeated'](),[(36,44),(37,45),(38,46),(39,47)])
        self.assertEqual(R['next_after'](39),'也接庚申己未')
        self.assertEqual(R['next_after'](47),'干并用神之墓及死奇')
        with self.assertRaises(ValueError):
            R['repeated'](R['LANDMARKS'][:-1])

    def test_scoring_has_no_fixed_offset_or_answer(self):
        x={i:[i%3,i%5,1,i%7,3,i%11] for i in range(36,49)}
        x[48]=[4+3*v for v in x[37]]
        scores=R['rank'](x)
        self.assertEqual(len(scores),78)
        self.assertEqual(scores[0][1:],(37,48))
        self.assertAlmostEqual(scores[0][0],1)
        self.assertAlmostEqual(R['correlation']([2,1,0],[0,1,2]),-1)

    def test_density_normalizes_unequal_cell_sizes(self):
        class RGB:
            mode="RGB"
            size=(3,2)
            def tobytes(self):
                return bytes(v for n in [127,128,255,0,0,0] for v in (n,n,n))
        self.assertEqual(R['density'](RGB(),2,2),[0.5,0,1,1])
