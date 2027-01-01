import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['head-warrior-3145','three-mouths-3146','tiger-bird-3147']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Heads(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_positive_examples(self):
        r=self.x
        self.assertEqual(len(''.join(r['text'].values())),69)
        self.assertEqual({g:v[0] for g,v in r['choices'].items() if len(v)==1},
                         dict(乙='子申',丙='亥酉',丁='亥酉',己='子申',壬='巳卯'))
        for n,e in zip('ABC',[0,12,21]):
            p=r['profiles'][n]
            self.assertEqual(sum(map(len,p['errors'].values())),e)
            self.assertEqual(sum(map(len,p['unlisted'].values())),51+e)

    def test_extra_conditions(self):
        for v in self.y.values():
            self.assertEqual(len(v['special']),20)
            for t in v['books'].values():
                self.assertEqual(t['K1X'],dict(yes=[],unknown=[]))
                self.assertEqual(t['C1']['yes'],[])
        a=self.y['A']['books']
        self.assertEqual(a['S'],a['Y'])
        self.assertEqual([len(a['S'][g]['yes']) for g in ['K1','K2','K3']],[16,10,10])
        self.assertEqual(set(a['F']['K1']['yes'])-set(a['S']['K1']['yes']),{'甲寅4昼','甲寅4夜'})
        self.assertEqual(a['T']['C1']['unknown'],['癸酉10夜','癸亥10昼'])

    def test_homes(self):
        for x in self.z.values():
            self.assertEqual(len(x),120)
            self.assertFalse(any(w.startswith('白朱') for w in x.values()))
            self.assertEqual([sum(w[i]==g for w in x.values()) for i,g in enumerate('白朱勾')],[18,12,12])
            self.assertEqual({w for w in x.values() if w[1]=='朱'},{'贵朱勾'})
        self.assertEqual(self.z['A']['甲子11昼'],'白青六')
        self.assertEqual(self.z['A']['乙丑11夜'],'贵朱勾')
