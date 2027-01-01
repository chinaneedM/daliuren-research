import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['hour-net-3138','black-warrior-3139','matched-generals-3140','station-lu-3141']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class HourNet(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_hour(self):
        a=self.x['cases']
        self.assertEqual(a['乙酉9']['pairs'],['申子','酉丑'])
        self.assertEqual(set(a['乙酉9']['words'].values()),{'申子辰'})
        self.assertEqual({n for n,w in a['庚辰3']['words'].items() if w.startswith('午')},set('KTDF'))
        self.assertEqual(self.x['diff'],{'丁酉9':['亥卯未','亥卯午']})
        for v in self.x['counts'].values():
            self.assertEqual(v['charts'],v['identical'])
        self.assertEqual(self.x['counts']['S']['hours'],510)
        self.assertEqual(self.x['counts']['S']['either'],216)

    def test_warrior(self):
        a=self.y
        self.assertEqual([len(a[k]) for k in ('joins','ding','earth')],[120,72,18])
        self.assertEqual({r['branch']+r['seat'] for r in a['joins'].values()},
                         {'辰酉','巳申','卯戌','子丑','寅亥'})
        self.assertEqual(len(set(a['joins'])&set(a['ding'])),6)
        self.assertEqual(max(r['metal'] for r in a['earth'].values()),2)
        self.assertEqual([sum(r[k] for r in a['relief'].values()) for k in ('water_hit','actual_hit')],[480,180])

    def test_hou(self):
        self.assertEqual(len(self.z),22)
        self.assertEqual({k for k in self.z if k.startswith('丁卯')},{'丁卯6昼','丁卯8昼','丁卯8夜','丁卯10夜'})
        self.assertEqual(sum(r['mask']=='00' for r in self.z.values()),10)
        self.assertFalse(any(r['mates'] for r in self.z.values()))
        self.assertEqual(len(set(k[:-1] for k in self.z)),21)

    def test_horse(self):
        self.assertEqual(set(self.w),{'丙寅10','戊寅10','壬申10','丙申4','戊申4','壬寅4'})
        self.assertTrue(all(r['cross'] and not r['straight'] for r in self.w.values()))
        self.assertEqual({k for k,r in self.w.items() if r['mask']=='00'},{'丙寅10','壬寅4'})
