import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["meng-reconciliation-3277","tai-month-use-3278","earth-sequence-3279","earth-return-3280"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class EarthReadings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_reconcile(self):
        self.assertEqual(self.x['keys'],724)
        self.assertEqual([v['绝2'] for v in self.x['counts'].values()],[33,34,33,34,34,34])
        self.assertEqual(self.x['yisi']['D'],'□□□')
        self.assertIn('| D | 27 | 31 | 29 | 1 | 33 | 2 |',
                      (ROOT/'SESSION-3192-D8-BIFA-19-TAI-AND-SEAT-STAGES-R1.md').read_text(encoding='utf-8'))

    def test_subject(self):
        for n,v in self.y.items():
            self.assertFalse(set(v['uses']) & set(v['outside']))
            self.assertEqual(v['counts']['孟财乘后'],8)
            if n in 'SY':
                self.assertEqual([v['counts'][i] for i in ['干上','用','同见','初乘后局']],[36,47,20,21])
                self.assertEqual({x[0] for x in v['lessonMatches']},{'庚午4','戊子1','戊午4'})

    def test_nonuniform(self):
        self.assertTrue(all(self.z['ordinary'].values()))
        self.assertEqual(self.z['omitted']+self.z['repeated'],['寅','申'])
        self.assertEqual(sorted(len(a) for a in self.z['scores'].values()),[0]*10+[6,6])
        self.assertEqual(set(self.z['impliedStart'].values()),{'巳','亥'})

    def test_child(self):
        a=self.w['examples']
        self.assertEqual([a[k]['flags']['mask'] for k in ['戊寅10','己巳10','戊子11','己未12']],
                         ['120','012','012','000'])
        self.assertEqual(a['己未12']['shen'],['常','贵'])
        self.assertEqual(a['己未12']['fromSeat'],'生')
        self.assertEqual(self.w['grid']['兼上夜贵'],4)
