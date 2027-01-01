import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['mutual-feed-3189','pair-clamp-3190','arc-end-3191','lodge-stages-3192']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Clamp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_both(self):
        a=self.x['rows']
        self.assertEqual(len(a),110)
        t=[v for v in a.values() if v['top'] and v['returning']]
        self.assertEqual(len(t),10)
        self.assertTrue(all('生' not in v['local'][1] for v in t))
        self.assertEqual([sum(v[c] and all('生' in p for p in v['local']) for v in a.values())
                          for c in ('top','returning')],[9,11])

    def test_arc(self):
        for n,t in self.y.items():
            self.assertEqual({k for k,v in t.items() if v['upper']=='全'},
                {'癸酉12','甲戌2','庚辰12','癸巳2','甲午12','庚子2'})
            self.assertEqual((t['丁卯12']['upper'],t['丁卯12']['lower']),('端未','全'))
            if n!='T':
                self.assertEqual((t['壬辰12']['upper'],t['壬辰12']['lower']),('内辰','内子'))
            self.assertTrue(all(v['step'] for v in t.values()))

    def test_endpoints(self):
        for a in range(12):
            for step in range(12):
                self.assertNotEqual((2*a+2*step)%12,1)
        for n,t in self.z['books'].items():
            self.assertEqual(set(t),{'庚'+b+'1' for b in '子寅辰午申戌'}|{'壬申1'})
            self.assertEqual(t['壬申1']['steps'],[9,6])
            self.assertFalse(set(t)&set(self.y[n]))

    def test_stage(self):
        for n,t in self.w['books'].items():
            for k,v in t.items():
                expected='生败带官旺衰病死墓绝胎养'[(2+int(k[2:]))%12]
                self.assertEqual(v['stages'],expected*3)
                self.assertEqual(v['distinct']==3,expected not in '绝带')
            self.assertEqual({k for k,v in t.items() if v['stages']=='衰衰衰'},set() if n=='K' else {'乙未3'})
        u=self.w['seats']['子']
        self.assertTrue(u['戊']['巳']['direct'])
        self.assertFalse(u['戊']['巳']['attacks'])
