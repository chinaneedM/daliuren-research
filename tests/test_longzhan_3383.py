import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["longzhan-six-3383","longzhan-title-3384","longzhan-pictures-3385","longzhan-calendar-3386"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Longzhan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_full_domain(self):
        for v in self.x['totals'].values():
            self.assertEqual(v['111'],16)
            self.assertEqual(sum(n for k,n in v.items() if k.isdigit())+v.get('missing',0),720)
        s=self.x['totals']['S']
        self.assertEqual((s['110'],s['101'],s['inAndOn'],s['anyYear']),(15,28,31,680))

    def test_annotations(self):
        self.assertEqual(len(self.y),27)
        self.assertEqual(sum(v['views']['S']['below'] for v in self.y.values()),24)
        for k,w in [('己卯3','丑亥酉'),('辛卯9','未亥卯'),('辛卯11','巳未酉'),('丁卯11','酉亥丑')]:
            self.assertEqual([a for a,v in self.y[k]['diagnostics'].items() if v[2]],[w])
        self.assertEqual({v for v in self.y['丁卯11']['codes'].values()},{'110'})

    def test_diagrams(self):
        for k,v in self.z.items():
            self.assertEqual(len(set(v['tables'].values())),1)
            if v['printed']:
                self.assertEqual(v['tables']['S'],v['printed'])
        self.assertEqual([p for p in 'ABC' if all(v['gauges'][p][0]==v['printedGods']
                         for v in self.z.values() if v['printedGods'])],['A'])
        self.assertEqual(self.z['乙卯11']['lowerAttacks'],[2])

    def test_dates(self):
        self.assertEqual(len(self.w),12)
        good={k:v for k,v in self.w.items() if v['offset']==0}
        self.assertEqual(len(good),3)
        self.assertEqual([k for k,v in good.items() if any(v['ages'].values())],['1992-08-07'])
        self.assertTrue(all(v['fromTerms']=='午' for v in good.values()))
        self.assertEqual(good['1992-08-07']['fromLunar'],'巳')
