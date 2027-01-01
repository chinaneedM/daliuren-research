import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['birth-tomb-3155','wealth-entry-3156','bird-ghost-3157','trine-generals-3158']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ReturnPaths(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_steps(self):
        for n,a in zip('KTDFSY',[6,6,4,3,5,5]):
            vals=self.x['rows']['申']
            t={k:v for k,v in vals.items() if n in v['words']}
            self.assertEqual([sum(v['route']==z for v in t.values()) for z in ('生墓','墓生')],[a,10])
            for k,v in t.items():
                if v['words'][n]['aligned']:
                    self.assertIn((1-int(k[2:]))%12,[4,10] if v['route']=='生墓' else [2,8])
        self.assertEqual(self.x['cases']['甲辰2']['words']['S']['relation'],['生','生','受克'])

    def test_run_length(self):
        self.assertEqual(self.y['runs'],{'酉寅未子':5,'寅未子巳':5})
        for n,t in self.y['books'].items():
            self.assertEqual({k for k,v in t.items() if v['p']},{'庚辰8','乙酉8','乙亥1'})
            self.assertEqual({k for k,v in t.items() if v['q'] and v['ghost']},
                             {'乙卯8','乙亥8','乙丑8','乙巳8'})
            for k,v in t.items():
                if v['allThree']:
                    self.assertTrue(v['f'] and k.endswith('8'))
                    self.assertIn(v['ground'][0]+v['w'],self.y['runs'])

    def test_bird(self):
        for n,t in self.z.items():
            self.assertEqual(sum(v['on_stem'] for v in t.values()),30)
        a=self.z['A']
        self.assertEqual({k[:1]+k[2:]+v['x'] for k,v in a.items() if v['on_stem']},
                         {'甲6夜酉','丙7夜亥','戊3昼卯','庚4夜巳','癸7昼未'})
        self.assertTrue(a['癸未7夜']['on_branch'])
        self.assertFalse(a['癸未7夜']['on_stem'])

    def test_trine_order(self):
        for n,t in self.w.items():
            t={k:v for k,v in t.items() if v['allEarth']}
            self.assertEqual(sum(k[0]=='丙' for k in t),7)
            self.assertEqual({v['gods'] for k,v in t.items() if k.startswith('丙')},{'贵常勾'})
            self.assertEqual(sum(k[0]=='癸' for k in t),4 if n=='T' else 9 if n in 'SY' else 10)
            self.assertFalse(any(v['gods']=='贵常勾' and k[0]=='癸' for k,v in t.items()))
