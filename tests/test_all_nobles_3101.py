import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
M,N=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py')))
     for f in ('all-nobles-3101','double-nobles-3102')]


class NobleVisibility(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=M['audit']()
        cls.n=N['audit']()

    def test_replay(self):
        for obj,f in [(self.m,'all-nobles-3101'),(self.n,'double-nobles-3102')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(f+'-r1.json')).read_text(encoding='utf-8')))

    def test_both_ends(self):
        for n,t in self.m.items():
            self.assertEqual(len(t['lesson_incident']),20)
            self.assertEqual(len(t['unknown']),6 if n=='T' else 0)
            self.assertFalse(t['triple'])
            self.assertEqual(set(t['four']),{'丁未11','癸丑11'})
            self.assertEqual(set(t['all_seven']),{'丁酉11','丁未11','癸丑11'})
            self.assertEqual(t['examples']['乙亥5']['mask'],'乘双无无无无无')
            self.assertEqual(t['examples']['丁酉11']['mask'],'乘双双坐乘双坐')

    def test_pair(self):
        t=self.n['overlap']
        self.assertEqual(len(t),120)
        self.assertEqual(len({k[:-1] for k in t}),102)
        self.assertEqual(len(self.n['cover']),10)
        self.assertEqual(self.n['cover']['己卯8']['slots'][1],'勾贵')
        left,right=t['乙酉5夜'],t['乙丑5夜']
        self.assertNotEqual(left['listed'],right['listed'])
        self.assertFalse(left['empty'] or right['empty'])
        for name in ('mounted','seat','hit','books'):
            self.assertEqual(left[name],right[name])
        self.assertEqual(t['丁卯3夜']['books']['F'],'丑亥酉')

    def test_filters(self):
        self.assertEqual([len(d['列见']) for d in self.n['summary'].values()],[26,28,30])
        for v in self.n['filters'].values():
            self.assertEqual((v['lower_bound'],v['errors']),(2,2))
            self.assertEqual(set(v['optimal']),{'3567','13567','34567','134567'})
            self.assertEqual(set(v['optimal']['3567']),{'乙酉5夜','癸巳11昼'})
