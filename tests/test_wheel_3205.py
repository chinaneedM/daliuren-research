import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["wheel-void-3205","wheel-lists-3206","five-ways-3207","salary-house-3208"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Wheel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_wood(self):
        self.assertEqual([sum(v['mask']==m for v in self.x.values()) for m in '012'],[26,5,5])
        self.assertEqual([sum(v['words'][n].startswith('卯') for v in self.x.values()) for n in 'KTDFSY'],[24,24,24,20,23,23])
        self.assertEqual(self.x['癸丑6']['words'],self.x['丁丑6']['words'])
        self.assertEqual((self.x['癸丑6']['mask'],self.x['丁丑6']['mask']),('1','2'))

    def test_lists(self):
        r=self.y['癸酉6']
        self.assertEqual(r['q']['depths'],{'卯':4,'亥':5})
        self.assertEqual(r['readings']['卯']['mask'],'012')
        self.assertEqual(r['readings']['亥']['mask'],'120')
        for n in 'KTDFSY':
            self.assertEqual(r['words'][n],'亥午丑' if n in 'SY' else '卯戌巳')
            self.assertEqual(sum(v['words'][n]=='卯酉卯' and v['listed'] for k,v in self.y.items() if k.endswith('7')),9)
        self.assertEqual(sum('卯' in v['q']['eligible'] for k,v in self.y.items() if k.endswith('6')),10)

    def test_seat(self):
        a=list(self.z['plates'].values())
        self.assertEqual(len(a),720)
        self.assertTrue(all(v['under']==(v['xy'][1]==v['base']) for v in a))
        rows=[v for v in a if v.get('source')=='main' and v['under']]
        self.assertEqual([len(rows),sum('2' in v['feeds'] for v in rows),sum('3' in v['feeds'] for v in rows)],[10,4,8])
        self.assertEqual(sum(v['dayDing'] and v['lifeDing'] for v in a),18)
        self.assertEqual(sum(v['under'] and v['wealth'] for v in a),12)

    def test_unique(self):
        self.assertEqual(len(self.w),60)
        self.assertEqual(len({k[:2] for k in self.w}),60)
        self.assertEqual(sum(bool(v['flags']) for v in self.w.values()),28)
        self.assertEqual(sum(v['mask']=='1' for v in self.w.values()),10)
        for k,v in self.w.items():
            self.assertEqual(int(k[2:]),1+(W['Z'].index(k[1])-W['Z'].index(v['u']))%12)
            self.assertEqual(self.z['plates'][k]['under'],k[0] in '甲丙戊庚壬')
            self.assertIn(v['mask'],'01')
        self.assertEqual({k for k,v in self.w.items() if ('墓' in v['flags'])!=v['dayTomb']},{'戊戌6','戊辰12'})
