import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["jia-eleven-3222","interval-names-3223","interval-reach-3224","interval-gate-3225"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Intervals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_shared_column(self):
        self.assertEqual(len(self.x),6)
        for k,v in self.x.items():
            self.assertEqual(v['words'],{n:'辰午戌' if n=='K' else '辰午申' for n in 'KTDFSY'})
            self.assertEqual(v['q']['depth_after_parity'],'辰')
            for w,a in v['trials'].items():
                self.assertEqual(a['ghost'],w[-1]=='申')
                self.assertEqual(a['follows'],a['ghost'])
        self.assertEqual(self.x['甲午11']['omitSeat'],dict(辰=1,申=1))
        self.assertEqual(self.x['甲午11']['q']['depths'],dict(辰=3,申=2))

    def test_table_scope(self):
        self.assertEqual(len(self.y['names']),24)
        for n,count in zip('KTDFSY',[107,110,115,114,115,115]):
            t=self.y['books'][n]
            self.assertEqual(len(t),120)
            self.assertEqual(sum(v['fits'] for v in t.values()),count)
            self.assertEqual(set(self.y['names'])-{v['w'] for v in t.values()},
                             set('午申戌 戌子寅 子戌申 申午辰 辰寅子'.split()))

    def test_derivation(self):
        rows={k:v for a in self.z.values() for k,v in a['rows'].items()}
        self.assertEqual(len(rows),120)
        self.assertEqual(sum(v['interval'] for v in rows.values()),115)
        for j,s in [('3','子申辰'),('11','午戌')]:
            miss=self.z[j]['miss']
            self.assertEqual(set(miss),set(s))
            for v in miss.values():
                self.assertEqual(v['localEither'],[])
        self.assertEqual(set(self.z['3']['miss']['子']['noLocal']),{'乙亥3','乙酉3','乙未3'})
        for n,count in zip('KTDFSY',[106,110,115,108,120,120]):
            self.assertEqual(sum(v['w']==self.y['books'][n][k]['w'] for k,v in rows.items()),count)

    def test_gate(self):
        t=self.w['rows']
        self.assertEqual(len(t),115)
        self.assertEqual(t['辛巳3']['干']['skyPlus'],'2')
        self.assertEqual(t['辛巳3']['干']['seatPlus'],'3')
        self.assertEqual(t['丙戌11']['干']['seatPlus'],'')
        for p,count in [('干',19),('支',7)]:
            diff=[k for k,v in t.items() if v[p]['skyMinus']!=v[p]['seatPlus']]
            self.assertEqual(len(diff),count)
            self.assertTrue(all(k.endswith('11') for k in diff))
