import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["lodge-conditioned-3323","lodge-chart-3324","lodge-duk-3325","lodge-xinmao-3326"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Duchuan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_day_conditioning(self):
        for mode,n in [('listed',24),('literal',10),('twoWays',15),('computed',18)]:
            r=self.x['filters'][mode]
            self.assertEqual(len(r['conflicts']),n)
            for name,q in r['conflicts'].items():
                self.assertTrue(q['pairs'])
                for d,p,a,e,z,b in q['pairs']:
                    self.assertEqual((X['NAMES'].index(b)-X['NAMES'].index(a))%60,e-d)
                    self.assertIn(a,r['choices'][p])
                    self.assertIn(b,r['choices'][z])
        for r in self.x['examples'].values():
            self.assertEqual(len(set(r['tables'].values())),1)
            self.assertIn(r['gang'],'丑未')
            self.assertEqual(r['tables']['S'][0],r['required'][0])

    def test_given_vs_computed(self):
        a,b,c,d,e,f=self.y
        self.assertEqual([a['matches']['A'],b['matches']['A']],[['昼'],['夜']])
        self.assertEqual([b['computed'][k]['seat'] for k in ['straight','six']],['午','申'])
        self.assertFalse(c['sameGeneral'])
        self.assertTrue(d['sameGeneral'])
        self.assertEqual(e['moon']['seat'],'子')
        self.assertEqual(f['gang'],'酉')

    def test_reverse(self):
        self.assertEqual(self.z['lessons']['raw'],'戌')
        for table in self.z['tables'].values():
            for profile in 'AB':
                for f in ['joint','hour','stem']:
                    self.assertEqual(table[profile][f],['辛卯6'])
            self.assertFalse(table['C']['joint'])
        self.assertEqual(len(self.z['tables']['S']['A']['xu']),10)

    def test_calendar(self):
        for row in self.w.values():
            self.assertEqual((row['day'],row['hour']),('辛卯','辛卯'))
            self.assertEqual(set(row['labels']['寅']['readings'].values()),{'未卯亥'})
            self.assertEqual(set(row['labels']['卯']['readings'].values()),{'戌巳子'})
            self.assertEqual(row['labels']['卯']['dayGenerals'],'勾后空')
