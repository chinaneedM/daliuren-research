import runpy
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['double-tomb-3110','five-nobles-3111','noble-coverage-3112']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Counts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_data(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_tombs(self):
        for d in ('hits','book2'):
            self.assertEqual(sum(bool(r['hours']) for r in self.x[d].values()),24)
        self.assertEqual({k for k in X['CITED'] if not self.x['book2'][k]['hours']},{'壬辰亥'})
        self.assertEqual(self.x['hits']['壬辰亥']['hours'],'昼夜')
        self.assertEqual(self.x['hits']['甲未丑']['hours'],'夜')
        self.assertEqual(self.x['bing']['丙申8']['void'],'辰巳')
        self.assertEqual(set(self.x['bing']['丙戌8']['towers'].values()),{'申丑午'})

    def test_five_and_six(self):
        expected={'丁酉11':5,'丁巳11':5,'癸亥11':5,'丁未11':6,'癸丑11':6}
        for n,t in self.y.items():
            self.assertEqual({k:v['count'] for k,v in t['matches'].items()},expected)
            self.assertEqual(t['matches']['癸丑11']['unvoided'],3)
            self.assertEqual(t['missing']+sum(t['counts'].values()),720)
            self.assertEqual(len(t['uncertain']),{'K':2,'T':13}.get(n,0))
        void=next(v for k,xy,v in X['S']['plates']() if k=='癸丑11')
        self.assertEqual(void,'寅卯')

    def test_conjunction(self):
        self.assertEqual(len(self.z['same']),10)
        self.assertEqual(len(self.z['both']),10)
        self.assertEqual({k[:2] for k in self.z['both']},set('甲申 庚寅 己卯 己亥 癸卯 癸亥 丁巳 丁酉'.split()))
        self.assertEqual(len(self.z['checks']),18)
        for k,v in self.z['checks'].items():
            if k[0]=='乙':
                self.assertEqual(v['upper'],'子申')
                self.assertTrue(all(not set(w)&set('子申') for w in v['books'].values()))
            else:
                self.assertEqual(set(v['books'].values()),{'酉亥丑' if k[0]=='丁' else '丑亥酉'})
