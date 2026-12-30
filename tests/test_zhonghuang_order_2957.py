from pathlib import Path
import runpy
import unittest

r=runpy.run_path(str(Path(__file__).resolve().parents[1] /
                    'study/research/zhonghuang-order-2957-r1.py'))


class ChapterOrder(unittest.TestCase):
    def setUp(self):
        self.g=r['starts'](r['NLC_GLOSS'])
        self.d=r['DAQUAN']

    def test_two_separate_anchors(self):
        self.assertEqual(self.g,''.join(r['NLC_VERSE']))
        self.assertEqual(self.g[4:6],'龙后')
        self.assertEqual(self.g[-2:],'空贵')
        self.assertEqual(self.d[1:],r['JICHENG'])
        self.assertEqual(len(set(r['JICHENG'])-set(r['NAMES_ONLY'])),9)

    def test_not_just_reverse_or_rotation(self):
        candidates=r['rotations'](self.d)|r['rotations'](self.d[::-1])
        self.assertEqual(len(candidates),24)
        self.assertNotIn(self.g,candidates)
        self.assertEqual(self.g,self.d[1:6]+self.d[6:][::-1]+self.d[0])

    def test_linear_and_circular_conditions(self):
        group=r['REPORT']
        self.assertEqual(r['matches'](self.g,group),[(5,'来意')])
        self.assertEqual(r['matches'](self.d,group),[])
        self.assertEqual(r['circular_blocks'](self.d,group['来意']),[2])
        self.assertEqual(r['circular_blocks'](self.d,group['官讼']),[7])
        self.assertNotEqual(self.g[:5],group['来意'])
        self.assertNotEqual(self.g[5:],group['官讼'])
        with self.assertRaises(ValueError):
            r['matches'](r['JICHENG'],group)
