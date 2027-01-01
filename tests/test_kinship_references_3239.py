import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["parent-readings-3239","kinship-roles-3240","grandchild-seat-3241","colour-number-3242"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class KinshipPositions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_two_parents(self):
        self.assertEqual(self.x['seats'],{'壬':'亥','癸':'丑'})
        for n in 'SY':
            v=self.x['books'][n]
            self.assertEqual([len(v['both'][s]) for s in ('子','亥','子亥','无')],[45,23,28,48] if n=='S' else [45,22,28,49])
            self.assertEqual(v['either']['甲子4'],'亥-----子')
        for v in self.x['labels'].values():
            self.assertNotEqual(v['sign'],v['stem'])

    def test_mediator(self):
        self.assertEqual([g for g,v in self.y['rows'].items() if v['shared']],list('甲乙'))
        a=self.y['mediators']
        self.assertEqual([x for x,v in a.items() if v['record']!=v['byStep']],['丁'])
        self.assertFalse(any(v['combined']==v['inlaw'] for v in a.values()))
        self.assertEqual({v['record'] for v in a.values() if v['home']!=v['inlaw']},{'庚申'})

    def test_day_chart(self):
        self.assertEqual(self.z['q']['eligible'],'寅')
        self.assertEqual(len(self.z['examples']),23)
        self.assertEqual([x['key'] for x in self.z['examples'] if x['seat']=='未'],['甲子6'])
        self.assertEqual([(x,v['matches']) for x,v in self.z['trials'].items() if v['matches']],[('辰','丑')])
        self.assertEqual(self.z['variants']['T'],'寅酉申')

    def test_night_chart(self):
        self.assertEqual(self.w['matches'],['未'])
        self.assertEqual(self.w['expected'],self.w['profiles'][1])
        self.assertEqual(len(self.w['field']),19)
        self.assertEqual(set(self.w['field'][7:]),set(W['Z']))
        self.assertEqual(len(self.w['product54']),8)
        self.assertEqual(len(self.w['cases']['S']),31)
        self.assertEqual(self.w['values'],dict(raw=54,twice=108,advance=540,both=1080,half=27,otherHalf=12))
