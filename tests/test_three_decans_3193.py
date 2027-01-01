import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['three-void-steps-3193','advance-retreat-3194','hold-or-move-3195','sky-on-void-3196']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ThreeDecans(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_decans(self):
        a=self.x['books']
        self.assertEqual([len(a[n]) for n in 'KTDFSY'],[10,10,11,11,12,12])
        self.assertEqual(len(set.intersection(*(set(v) for v in a.values()))),9)
        self.assertEqual([n for n in a if '乙卯3' in a[n]],['F'])
        for v in a.values():
            for k,r in v.items():
                self.assertTrue(k.endswith('3') and r['walk'] and r['mask']=='120')

    def test_chain(self):
        self.assertEqual([sum(r['full'] for r in self.y[n].values()) for n in 'KTDFSY'],[7,7,11,10,10,10])
        for v in self.y.values():
            for r in v.values():
                self.assertTrue(r['aligned'])
                self.assertEqual(r['full'],r['mask']=='132')

    def test_back(self):
        self.assertEqual(self.z['戊申2']['words']['S']['back'],'辰巳午')
        self.assertEqual(self.z['癸丑12']['generals'][0],'玄玄')
        self.assertEqual(self.z['丁巳2']['words']['S']['mask'],'001')
        self.assertTrue(all(r['off']=='000' for v in self.z.values() for r in v['words'].values() if r['mask']=='132'))

    def test_sky(self):
        a=self.w['sky']
        self.assertEqual([sum(r['mask']==m for r in a.values()) for m in '0123'],[83,17,17,3])
        self.assertEqual(sum(r['leak'] for r in a.values()),12)
        self.assertEqual(a['辛卯11昼']['mask'],'0')
        v=self.w['remote']
        self.assertEqual([sum(r['source']==m for r in v.values()) for m in ('蒿矢','弹射')],[40,25])
        self.assertTrue(all(len(r['fit'])==1 for r in v.values()))
        for n,num,hits in zip('KTDFSY',[61,58,63,63,65,65],[44,42,46,46,46,46]):
            rows=[r['words'][n] for r in v.values() if r['words'].get(n,{}).get('match')]
            self.assertEqual(len(rows),num)
            self.assertEqual(sum(r['mask'][0]!='0' or g[0]=='空' for r in rows for g in r['gods']),hits)
        self.assertEqual({k for k,r in v.items() if r['words']['S']['mask'][0]=='0' and r['words']['S']['gods'][1][0]=='空'},{'己巳4','己亥10'})
