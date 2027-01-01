import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["sangmen-3411","lide-pictures-3412","lide-classes-3413","lide-titles-3414"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Lide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_mourning(self):
        s=self.x['totals']['S']
        self.assertEqual([s[k] for k in ('first','direct','tiger','both')],[621,291,79,45])
        self.assertEqual([v['month'] for v in self.x['rows']['乙亥5']],[1,9])

    def test_figures(self):
        self.assertTrue(all(len(set(v['tables'].values()))==1 for v in self.y.values()))
        self.assertEqual(self.y['辛丑2']['options']['A'][1]['six'],'BBBB')
        for p in 'ABC':
            self.assertFalse(self.y['甲子9']['options'][p][1]['on']=='酉' and
                             self.y['甲子3']['options'][p][0]['on']=='卯')

    def test_classes(self):
        self.assertEqual(len(self.z['rows']),240)
        for n,v in self.z['counts'].items():
            self.assertEqual(sum(v[k] for k in Z['TYPES'])+v['other'],240)
            self.assertEqual(v['n']+v['split'],v['other'])

    def test_exceptions(self):
        self.assertEqual(set(self.w['anomalies']),{'癸未6','壬戌3','壬戌10'})
        self.assertEqual(sum(v['title'] for v in self.w['stats'].values()),136)
        opts=self.w['anomalies']['壬戌10']['options']
        self.assertEqual({k for k,v in opts.items() if v['door'] and v['code']=='BBBB'},set('子午'))
