import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["gate-targets-3230","lesson-boundaries-3231","approach-and-return-3232","through-the-boundary-3233"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class GatePlacement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_gate_offsets(self):
        self.assertEqual({k for k,v in self.x['misses'].items() if not v},{'本座0','上神0'})
        for v in self.x['rows'].values():
            self.assertEqual(v['offsets']['本座'],v['offsets']['上神'])
            self.assertEqual(v['offsets']['上神'],v['index']-2)
            self.assertEqual(v['tables']['F'],v['w'])
        self.assertEqual(self.x['rows']['乙未11']['sameMark'],'12')
        a=self.x['scope']
        self.assertEqual(len(a),282)
        self.assertEqual(sum(bool(set(v['hits'])&{'初逆','末顺'}) for v in a.values()),146)

    def test_boundaries(self):
        for n,count in zip('KTDFSY',[59,54,62,61,63,63]):
            v=self.y['books'][n]
            self.assertEqual(len(v['reentry']),count)
            self.assertEqual(v['four']['内外内'],count+len(v['other']))
        self.assertEqual(len(self.y['books']['S']['conflict']),238)
        self.assertIn('丙寅8',[v['key'] for v in self.y['books']['S']['reentry']])

    def test_bearing(self):
        a=self.z['books']['S']
        self.assertEqual(len(a['middle']),54)
        self.assertEqual(len(a['not_return']),7)
        self.assertTrue(all(k[2:]=='1' for k in a['not_return']))
        for k,label in zip(['丁酉2','丁亥11','癸未12','己酉2'],['支→干','干→支','支→支','他→支']):
            self.assertIn(k,a['pairs'][label])
        for n,v in self.z['books'].items():
            self.assertEqual(len(v['double']),3)
            self.assertEqual(sum(map(len,v['pairs'].values())),sum(self.y['books'][n]['four'].values()))

    def test_border(self):
        a=self.w['examples']
        self.assertEqual(a['戊子12']['upperRead']['gap'],'巳')
        self.assertEqual(a['戊子12']['lowerRead']['gap'],'丑')
        self.assertEqual(a['戊子12']['generals'][1][0],'朱')
        self.assertEqual(a['丙寅12']['generals'][0][-1],'青')
        self.assertEqual(a['甲子2']['mask'],'013')
        for t in self.w['books'].values():
            self.assertEqual(sum(v['code']=='中界外' for v in t.values()),5)
            self.assertEqual(sum(v['code']=='中中界' for v in t.values()),3)
