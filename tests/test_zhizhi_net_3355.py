import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["zhizhi-net-index-3355","duchuan-homonyms-3356","zhizhi-prison-3357","zhizhi-net-sets-3358"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ZhizhiNet(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_headings(self):
        self.assertEqual(len(self.x),720)
        self.assertEqual({k for k,v in self.x.items() if v['computed']!=v['upper']},
                         {'丙戌1','甲午7','戊申1'})
        self.assertEqual(sum(bool(x['labels']) for x in self.x.values()),46)
        self.assertEqual(sum(len(x['labels']) for x in self.x.values()),96)

    def test_duchuan(self):
        self.assertEqual(sum(x['initialSelf'] for x in self.y.values()),18)
        self.assertEqual(sum(x['title'] for x in self.y.values()),10)
        for x in self.y.values():
            if x['title']:
                self.assertTrue(x['initialSelf'] and x['example'])
            if x['example']:
                self.assertEqual(x['tables']['S'],x['example'])

    def test_prison(self):
        self.assertEqual(len(self.z),96)
        for tie,expect in [('tied',(13,3)),('altTie',(15,2)),('',(24,4))]:
            v=[x for x in self.z.values() if x.get(tie,True) and x['inside'] and x['enemy']]
            self.assertEqual((len(v),sum(x['title'] for x in v)),expect)
        self.assertFalse(self.z['丁卯6']['tied'])
        self.assertTrue(self.z['丁卯6']['altTie'])
        self.assertFalse(self.z['丁卯6']['altInside'])

    def test_nets(self):
        v=self.w['counts']
        self.assertEqual(v['天网']['attack'],8)
        self.assertEqual(v['罗网']['cross'],4)
        rows=self.w['rows']
        self.assertEqual([k for k,x in rows.items() if x['label']=='罗网' and
                          not x['tests']['selfFront'] and not x['tests']['cross']],['乙酉9'])
        self.assertEqual(sum(len(x['hours']) for x in rows.values() if x['label']=='天网'),20)
