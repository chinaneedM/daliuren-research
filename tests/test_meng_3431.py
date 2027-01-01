import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["xuantai-titles-3431","meng-pairs-3432","four-horses-3433","meng-generals-3434"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Meng(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_titles(self):
        self.assertEqual(len(X['LABELS']),116)
        self.assertEqual(len(X['FOUR']),34)
        self.assertTrue(all(k[2:]=='6' for k in X['FOUR']))
        for n,count in zip('KTDFSY',[111,103,115,116,116,115]):
            g=[(k,v) for k,o in self.x.items() for v in o['words'].values()
               if n in v['tables'] and v['status']=='孟']
            self.assertEqual(sum(bool(self.x[k]['title']) for k,v in g),count)
            self.assertEqual(len(g),count+8)

    def test_two_words(self):
        for k,v in self.y.items():
            if k[0]=='丙':
                self.assertEqual(v['first'],v['both'])
                self.assertNotIn(v['on'],['亥申','申亥'])
        g=[v for k,v in self.y.items() if k[0]=='寅' and 'S' in v['tables']]
        self.assertEqual(sum(v['both'] and v['first'] for v in g),3)
        self.assertEqual(sum(v['on'] in ('申巳','巳申') for v in g),7)

    def test_horses(self):
        g=[v for v in self.z['rows'].values() if 'S' in v['tables']]
        self.assertEqual(sum(v['choices'] for v in g),75*729+28*216)
        self.assertEqual(sum(v['both'] for v in g),58)
        for v in g:
            self.assertEqual(len(v['outside']),3*v['unique'])

    def test_no_three(self):
        self.assertEqual(len(self.w),127)
        self.assertEqual(set(self.z['rows']),set(self.w))
        for v in self.w.values():
            self.assertLessEqual(len(v['residual']),2)
            self.assertNotIn('玄朱勾',v['possible'])
            for d in v['periods'].values():
                self.assertLessEqual(d['targets']['玄朱勾'],1)
        self.assertEqual([sum(w in d['expanded'] for v in self.w.values() if 'S' in v['tables']
                              for d in v['periods'].values()) for w in W['WORDS']],[9,0,11,10])
