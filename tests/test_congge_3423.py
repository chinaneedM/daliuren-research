import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["quzhi-mounts-3423","trine-rotations-3424","congge-initial-3425","gui-metal-3426"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Congge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_clauses(self):
        for c,counts in zip(X['CLAUSES'],[(4,4,1,1),(7,6,5,6),(9,8,7,5),(7,4,2,1)]):
            g=[(k,v) for k,v in self.x.items() if k.endswith(c) and 'S' in v['strict']]
            self.assertEqual((len(g),sum(v['in_up'] for k,v in g),sum(v['in_two'] for k,v in g),
                              sum(v['strict']['S'][0]==c[0] for k,v in g)),counts)
        for n in 'KTDFSY':
            self.assertEqual(*[{k[:-3] for k,v in self.x.items() if k.endswith(c) and n in v['strict']}
                               for c in ['亥未蛇','未卯后']])

    def test_seat(self):
        self.assertFalse(any(self.y['words']['卯未亥']['tables'].values()))
        self.assertEqual(len(self.y['cases']),7)
        for k,v in self.y['cases'].items():
            self.assertTrue(v['variants'])
            for h in v['variants'].values():
                self.assertEqual(h['read'],'先直后曲' if v['note']=='先直后曲' else '先曲后直')
        self.assertEqual({h['position'] for k,v in self.y['cases'].items() if v['note']=='先直后曲'
                          for h in v['variants'].values()},{1,2,3})

    def test_three_earth(self):
        for k,v in self.z.items():
            if v['metal']:
                self.assertNotEqual(v['first'],'丑')
                self.assertEqual(v['earth']['A'],['夜'])
            else:
                self.assertFalse(any(v['earth'].values()))
        self.assertEqual(self.z['丁丑5巳丑酉']['g']['A'][1],'常勾贵')

    def test_metal_six(self):
        for n in 'KTDFSY':
            g=[(k,v) for k,v in self.w.items() if n in v['tables'] and v['metal']]
            self.assertEqual({k for k,v in g if '六' in ''.join(v['g']['A'])},
                             {a+b+'9酉丑巳' for a in '乙己辛' for b in '丑巳'})
            self.assertEqual(sum('玄' in s for k,v in g for s in v['g']['A']),16 if n in 'SY' else 20)
        self.assertEqual(self.w['癸未5巳丑酉']['tables'],list('KTDF'))
        self.assertEqual(self.w['癸酉9酉丑巳']['g']['A'][0],'勾常贵')
