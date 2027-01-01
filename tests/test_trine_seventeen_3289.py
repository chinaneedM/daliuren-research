import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["trine-seventeen-3289","trine-proof-3290","metal-general-3291","earth-travel-3292"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class TrineSeventeen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_collation(self):
        self.assertEqual(len(self.x),24)
        listed={w for w,r in self.x.items() if r['listed']}
        self.assertEqual(len(listed),17)
        for label,size in zip('KTDFSY',[112,106,114,116,118,117]):
            self.assertEqual(sum(len(r['tables'][label]) for r in self.x.values()),size)
            self.assertEqual({w for w,r in self.x.items() if set(r['tables'][label])-set(r['offStep'][label])},listed)
            self.assertEqual(self.x['午戌寅']['tables'][label],['丁亥10'])
            self.assertEqual(len(self.x['巳酉丑']['tables'][label]),4 if label in 'KT' else 0)

    def test_generator(self):
        for j,direction,miss in [('9','顺','丑卯巳午戌'),('5','逆','丑辰')]:
            r=self.y[j]
            self.assertEqual(''.join(r['miss']),miss)
            self.assertEqual({v['w'] for v in r['rows'].values() if v['regular']},
                             {w for w,v in self.x.items() if v['listed']==direction})
            for k,v in r['rows'].items():
                if v['regular']:
                    self.assertIn(k,self.x[v['w']]['tables']['S'])
        t=self.y['reverse']
        self.assertEqual(len(t),12)
        self.assertEqual(t['丁亥10']['up'],t['己亥10']['up'])
        self.assertEqual(t['己亥10']['path'],'蒿矢')
        self.assertEqual([k for k,v in t.items() if v['path']=='昴星'],['丁亥10'])
        self.assertEqual(len(self.y['otherMao']),16)
        self.assertEqual([k for k,v in self.y['otherMao'].items() if v['trine']],['丁亥10'])

    def test_metal(self):
        for n,r in self.z['tables'].items():
            self.assertFalse(r['iniChou'])
            self.assertEqual(len(r['metal']),sum(len(v['tables'][n]) for w,v in self.x.items() if set(w)==set('巳酉丑')))
            self.assertEqual(len(r['atChou']),10 if n=='T' else 11)
        self.assertEqual(len(self.z['profiles']),6)
        for r in self.z['profiles'].values():
            for p,words in r['positions'].items():
                self.assertEqual([i for i in range(3) if {w[i] for w in words}==set('勾空')],[1])

    def test_season(self):
        for n,v in self.w['stats'].items():
            self.assertEqual(sum(v[k] for k in ('DH','D-','-H','--')),12*v['earth'])
            self.assertEqual(v['ding']*12,v['DH']+v['D-'])
        t=self.w['rows']['乙巳10']
        self.assertEqual((t['up'],t['ding'],t['post']),('未戌申亥','未','亥'))
        self.assertEqual(set(t['tables']),set('KDFSY'))
        for v in t['tables'].values():
            self.assertEqual(v,dict(w='未戌丑',horse=[3,9],dingPlaces=[1],horseInitial=[]))
        self.assertEqual(self.w['stats']['S']['--'],248)
