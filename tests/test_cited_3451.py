import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["cited-lines-3451","middle-end-3452","broken-end-3453","return-mother-3454"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Cited(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_yi(self):
        self.assertEqual(sum(self.x['count'].values()),66)
        c=self.x['rows']
        self.assertEqual((len(c),sum(len(v['exact'])==1 for v in c.values())),(16,11))
        self.assertEqual(set(c['災眚']['exact']),{'小過6','復6'})
        self.assertFalse(c['係丈夫失小人']['ordered'])

    def test_joint(self):
        self.assertEqual(self.y['steps'],{'丑寅卯':1,'辰卯寅':11})
        c=[v for v in self.y['rows'].values() if 'S' in v['table']]
        self.assertEqual([sum(v['control']==p for v in c) for p in ('00','01','10','11')],[401,194,101,24])
        self.assertTrue(all(v['control']=='10' for v in c if v['chain']))
        self.assertEqual(sum(v['control']=='10' and v['reverse'] for v in c),23)

    def test_break(self):
        for n in 'KTDFSY':
            d={k:v for k,v in self.z['rows'].items() if n in v['table'] and 'first' in v['end']}
            self.assertTrue(all('first' not in v['control'] for v in d.values()))
            self.assertEqual({k[:-3] for k,v in d.items() if 'middle' in v['control']},{'丁卯1','己卯1','辛卯1','壬申1'})

    def test_mother(self):
        a={k for k,v in self.w.items() if v['upper']==v['general']=='受生'}
        b={k for k,v in self.w.items() if v['first']==v['last']=='受生'}
        self.assertEqual((len(a),len(b),len(a&b)),(60,57,6))
        self.assertTrue('乙丑8昼' in a-b and '丁卯9夜' in b-a)
        for v in self.w.values():
            if v['chain']==['克','克']:
                self.assertEqual(v['upper'],'受生')
            if v['chain']==['生','生']:
                self.assertEqual(v['upper'],'克')
