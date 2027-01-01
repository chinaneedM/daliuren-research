import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["sijue-3391","zai-e-months-3392","zai-e-years-3393","fuyang-tiangui-3394"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Sijue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_rotation(self):
        for i,soil in enumerate('水火'):
            v=self.x[soil]
            self.assertEqual(len(v['rows']),60)
            self.assertTrue(all(k.endswith('6') for k in v['rows']))
            self.assertEqual(v['counts']['S']['first'],13+i)
            self.assertEqual([k for k,r in v['rows'].items() if k[0]=='甲' and r['positions']],['甲辰6'])
            self.assertEqual(set(v['rows']['甲辰6']['tables'].values()),{'午丑申'})

    def test_months(self):
        self.assertEqual([(v['n'],v['diffs']) for v in self.y['months'] if v['diffs']],[(9,['三邱']),(12,['三邱'])])
        self.assertEqual(self.y['cases']['乙丑10']['firstMatches']['五墓'],[1,2,3])

    def test_years(self):
        self.assertEqual(list(self.z['yihai']),['乙亥5昼'])
        self.assertEqual(self.z['totals']['yearFirst'],720)
        self.assertEqual((len(self.z['doubles']),sum(v[-1] for v in self.z['doubles'])),(120,58))
        self.assertTrue(all(abs(Z['Z'].index(k[1])-Z['Z'].index(Z['L']['Q']['HOMES'][k[0]])) in (4,8)
                            for k,*_ in self.z['doubles']))

    def test_titles(self):
        self.assertEqual(self.w['totals'],dict(anyMiddle=529,firstMiddle=234,firstDirect=114))
        for k,r in self.w['rows'].items():
            self.assertEqual(len(set(r['tables'].values())),1)
            a,b=r['choices'].values()
            self.assertFalse(set(a['first']) & set(b['first']))
            self.assertEqual(bool(a['direct']),k!='己巳6')
