import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["pan-zhu-titles-3415","pan-zhu-return-3416","pan-zhu-datong-3417","longzhan-lide-guide-3418"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ReturnToPlate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_locals(self):
        self.assertEqual(len(self.x),8)
        for k,w in [('庚午3','午辰寅'),('癸卯3','丑亥酉')]:
            self.assertTrue(self.x[k]['words'][w]['scope']['upper'])
        d=self.x['丁未9']['words']['亥卯未']
        self.assertEqual(d['missing'],'未')
        self.assertTrue(d['scope']['literal'])

    def test_closure(self):
        t=self.y['totals']['S']
        self.assertEqual([t[k] for k in ['upper','literal','closed','upperOpen','closedMissing']],[132,214,117,112,97])
        self.assertTrue(all(v['closed']==v['closed3'] for v in self.y['totals'].values()))
        self.assertFalse(self.y['rows']['辛亥2']['closed'])
        self.assertFalse(self.y['rows']['甲子5']['literal'])

    def test_dates(self):
        for model in 'DS':
            self.assertEqual(sorted(d for c in self.z.values() for d,v in c.items() if v[model]['status']=='full'),
                             ['1450-01-19','1491-02-04','1504-09-05'])
        self.assertEqual(self.z['甲子2']['1551-01-21']['lunar']['day'],5)

    def test_independent(self):
        self.assertEqual(self.w,dict(upper=132,literal=214,closed=117,dragon=44,star=56,
                       sameGhost=3,call=11,clamp=201,inner=39,outer=51,doors0=516,doors1=168,
                       doors2=36,前前前前=15,后后后后=16,前后前后=20,后前后前=12,other=177,ugly=3,uglyPlus=13))
