import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["fox-and-seat-3201","house-relief-3202","end-feeds-3203","generals-relief-3204"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class FoxAndSeat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_two_sources(self):
        self.assertEqual({k for k,v in self.x.items() if v['same']},{'丁未8','丁未9'})
        self.assertFalse(self.x['辛亥12']['branch'])
        self.assertEqual(sum(k.startswith('辛') and k.endswith('12') and v['ground'] for k,v in self.x.items()),6)

    def test_ghost(self):
        for n,a in self.y['hidden'].items():
            self.assertEqual({k for k,v in a.items() if v['ratGhost']},{'己亥12'})
            self.assertFalse(any(v['decGhost'] for v in a.values()))
            self.assertEqual([a['己亥12'][u] for u in ('rat','dec')],['乙','辛'])
            t=self.y['visible'][n]
            self.assertEqual(t['壬辰10']['mask'],'200')
            self.assertEqual(t['丙申5']['pos'],'4')
            self.assertEqual(t['己丑12']['pos'],'3')
            if n!='T':
                self.assertEqual(t['癸亥10']['rescue'],'2')

    def test_initial(self):
        self.assertFalse(any(self.z['counterexamples'].values()))
        for n,total in zip('KTDFSY',[39,33,36,37,36,36]):
            t=self.z['books'][n]
            self.assertEqual(len(t),total)
            self.assertEqual(t['己丑6']['st'],'绝')
            self.assertEqual({k for k,v in self.z['controls'][n].items() if v['house']},{'丙子6','丙午6'})
            self.assertEqual(t['甲午6']['mask'],'012')

    def test_host(self):
        for n,t in self.w.items():
            self.assertEqual(t['庚午5']['byTop'],n in 'KTDF')
            self.assertEqual(t['壬子5']['w'],'未卯亥')
            self.assertEqual(t['壬子9']['w'],'未亥卯')
            self.assertEqual(sum('传制将' in v['tags'][1] for v in t.values()),10+int(n in 'SY'))
            self.assertEqual(t['辛巳5']['tags'],[['传将干'],['传将干']])
            self.assertEqual(t['癸巳5']['tags'][0],['将传干'])
            self.assertEqual({k for k,v in t.items() if '乙贵德' in v['tags'][1]},{'乙丑9','乙巳9'})
