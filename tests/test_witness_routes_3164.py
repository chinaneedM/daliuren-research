import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['witness-routes-3164','single-wealth-3165','two-wealth-paths-3166','ghost-under-wealth-3167']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Wealth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_windows(self):
        for k,x in self.x['rows'].items():
            for v in x['hits'].values():
                self.assertEqual(v,[] if k=='丙申子辰申' else [x['implied']])
        for k,xy,w,mask in [('辛亥5','午未','未卯亥','012'),('辛亥9','寅卯','未亥卯','201'),
                            ('丙申5','丑辰','子申辰','201'),('丙申9','酉子','酉丑巳','201')]:
            a=self.x['cases'][k]
            self.assertEqual(a['tops']['xy'],xy)
            for v in a['words'].values():
                self.assertEqual((v['word'],v['mask']),(w,mask))

    def test_survivor(self):
        for n,t in self.y['books'].items():
            self.assertEqual(len(t),20)
            self.assertEqual(sum(len(r['real'])==1 for r in t.values()),7)
            self.assertEqual({k for k,r in t.items() if r['strict']},
                             {'丙申5','己酉9','己丑5' if n in 'SY' else '庚午5'})
            self.assertEqual({k for k,r in t.items() if r['controls']},{'丙子5','丙申5','丙辰5'})
            self.assertEqual({k for k,r in t.items() if r['controls'] and r['strict'] and r['middle']},
                             {'丙申5'})
            for v in t.values():
                self.assertEqual(v['mask'].count('1'),v['mask'].count('2'))
                self.assertNotIn('3',v['mask'])

    def test_routing(self):
        for n,t in self.z['books'].items():
            self.assertEqual(t['壬戌5']['tags'],['还债支'])
            self.assertEqual(t['壬寅5']['tags'],['财鬼干','财鬼支'])
            self.assertEqual('甲申5' in t,n=='F')
            self.assertIn('壬寅7',self.z['ends'][n])
            self.assertNotIn('壬寅7',t)
        self.assertEqual(self.z['cases']['丁丑9']['words']['S']['generals'],['朱阴空','贵常勾'])

    def test_hidden_positions(self):
        h,b,t=self.w['hidden'],self.w['branch'],self.w['borrow']
        self.assertEqual((len(h),len(b),len(t)),(24,24,32))
        self.assertFalse(set(h)&set(b))
        self.assertEqual(h['丁卯11']['stem'],b['丁卯7']['stem'])
        self.assertEqual(sum(x['mask']=='2' for x in h.values()),6)
        self.assertEqual(sum(x['same'] for x in t.values()),12)
