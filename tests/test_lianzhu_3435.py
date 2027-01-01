import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["quanju-xuantai-guide-3435","lianzhu-titles-3436","lianzhu-direction-3437","chaori-positions-3438"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Lianzhu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_independent(self):
        self.assertEqual(self.x['all'],720)
        f=self.x['features']
        self.assertEqual([f[c] for c in '水火木金'],[28,18,41,31])
        self.assertEqual([f[c] for c in 'tri side earth meng horse wealth all_four'.split()],
                         [118,41,39,124,103,31,42])
        self.assertEqual((f['both'],f['together'],f['earth_generals'],f['three']),(16,6,4,0))
        self.assertEqual(len(self.x['queen']),8)

    def test_titles(self):
        self.assertEqual(len(Y['LABELS']),100)
        for n,num in zip('KTDFSY',[91,81,100,100,100,100]):
            g=[t for v in self.y.values() for t in v['words'].values() if n in t['tables']]
            self.assertEqual(sum(t['fit']=='同' for t in g),num)
            self.assertFalse(any(t['fit']=='反' for t in g))

    def test_direction(self):
        g=[(k,v) for k,v in self.z.items() if 'S' in v['tables']]
        self.assertEqual([sum(v[p] for k,v in g) for p in ('sky','ground','empty','initial')],
                         [36,29,40,19])
        for k,v in self.z.items():
            expected=1 if v['d']==-1 else 0 if k[0] in '丙丁' else 2 if k[0] in '壬癸' else 1
            for h in v['g'].values():
                self.assertEqual(sum(t['agree'] for t in h.values()),expected)
            if v['sky']!=v['ground']:
                self.assertIn(v['flags']['mask'],('001','200'))

    def test_ends(self):
        self.assertEqual(set(self.w),set(self.z))
        for n in 'KTDFSY':
            g=[(k,v) for k,v in self.w.items() if n in v['tables']]
            self.assertFalse(any('三' in v['last'] for k,v in g))
            self.assertEqual({k[:-3] for k,v in g if '四' in v['first'] and '一' in v['last']},
                             {'丙寅12','戊寅12','壬寅2'})
            self.assertEqual({k[:-3] for k,v in g if '二' in v['first'] and '支' in v['last']},
                             {'甲午12','甲戌2'})
        self.assertEqual(self.w['甲午12辰巳午']['death'],'死')
        self.assertEqual(self.w['壬申2戌酉申']['last'],['支'])
