import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["transfer-to-closed-3268","tortoise-chart-3269","count-four-3270","yimao-direction-3271"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ClosedTransfer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_scope(self):
        for n,v in self.x.items():
            self.assertEqual(sum(v['grid'].values()),1440)
            self.assertEqual(sum(c for k,c in v['grid'].items() if k.startswith('转查')),864)
            self.assertFalse(v['extra'])
            if n in 'SY':
                self.assertEqual(v['grid']['转查无'],841)
                self.assertEqual(v['grid']['相克无'],563)
                self.assertEqual(len(v['cases']),36)
        self.assertEqual(set(self.x['F']['cases'])-set(self.x['S']['cases']),{'甲寅4昼','甲寅4夜'})

    def test_chart_identity(self):
        self.assertEqual([k for k,v in self.y.items() if len(v['agrees'])==4],['甲子5'])
        self.assertEqual([v['mask'] for v in [self.y['甲子5'],self.y['甲辰5']]],['120','201'])
        self.assertTrue(all(v['seats']=='申巳辰' for v in self.y.values()))
        self.assertEqual([k for k,v in self.y.items() if v['tailMatches']],['甲辰5'])

    def test_references(self):
        self.assertEqual(self.z['grid'],{'000':100,'001':10,'010':10,'100':22,'111':2})
        self.assertEqual([k for k,v in self.z['rows'].items() if len(set(v[2:]))==1],['甲戌4昼','甲戌4夜'])

    def test_yimao(self):
        self.assertEqual(self.w['matches'],['乙卯8昼'])
        v=self.w['rows']['乙卯8']
        self.assertEqual(set(v['trans'].values()),{'寅未子'})
        self.assertEqual(v['atNoon'],'亥')
        d=v['side']['昼']
        self.assertEqual(d['yinSeat'],'卯')
        self.assertEqual(d['degree'],'子')
        self.assertEqual(set(d['gates'].values()),{''})
