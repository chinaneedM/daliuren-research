import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["earth-derive-3297","noble-ground-3298","trine-conflicts-3299","trine-pairs-3300"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class EarthTrine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_derive(self):
        self.assertEqual(sum(self.x['counts'].values()),720)
        self.assertEqual(self.x['counts']['取土'],25)
        self.assertEqual(self.x['rows']['乙卯10']['depths'],{'未':1,'酉':2})
        self.assertEqual(self.x['rows']['癸酉4']['depths'],{'戌':1,'午':2})
        self.assertEqual(self.x['earth'],{k:t['S'] for k,b,u,x,t in Y['entries']() if Y['earth'](t['S'])})
        self.assertEqual({k[0] for k in self.x['earth']},set('乙丁己辛壬癸'))

    def test_noble(self):
        for p,v in self.y.items():
            self.assertEqual(v['allDays'],dict(examined=1440,onHeaven=0,onGround=240,onGroundStep3=72))
            self.assertEqual({k[0] for k in v['signed']},set('甲戊庚'))
            self.assertEqual(len(v['earth']),78)
            for r in v['earth'].values():
                self.assertFalse(r['position'] or r['above'] or r['displacement']%3)

    def test_three_scopes(self):
        for n,v in self.z['counts'].items():
            self.assertEqual(v['仲']['he'],10)
            self.assertEqual(v['仲']['oldBoth'],1)
            self.assertEqual(v['任']['oldBoth'],14)
            self.assertEqual(v['任']['both'],29)
            self.assertEqual(v['任']['wide']-v['任']['old'],15)
        self.assertEqual(self.z['samples']['戊子9']['辰申子']['edges']['支初'],'刑')
        self.assertEqual(self.z['samples']['戊子9']['辰申子']['edges']['干末'],'破')
        self.assertEqual(self.z['samples']['丙子9']['酉丑巳']['edges']['干初'],'刑')

    def test_partners(self):
        self.assertEqual(self.w['distribution'],{'0':20,'2':72,'4':96,'6':32})
        self.assertEqual(sum(v['trine'] for v in self.w['equal'].values()),4)
        self.assertFalse(self.w['equal']['子寅辰']['trine'])
        for x,(h,p,t) in self.w['partners'].items():
            self.assertEqual((Z['Z'].index(h)-Z['Z'].index(p))%4,0)
            self.assertEqual(t,W['P'][h])
            self.assertEqual(p,Z['BREAK'][x])
            self.assertIn('合',Z['pair'](x,h))
        for n,d in self.w['actual'].items():
            self.assertEqual(set(d),set(self.w['actual']['S']))
            self.assertEqual(sum(map(len,d.values())),29)
            self.assertEqual(sum(v[0][0]=='干' for v in d.values()),21)
            self.assertEqual(sum(v[0][4]==v[0][5] for v in d.values()),7)
            for k,rows in d.items():
                w=next(w for w,r in self.z['samples'][k].items() if n in r['tables'])
                for role,x,h,p,i,j in rows:
                    self.assertEqual((w[i-1],w[j-1]),(h,p))
