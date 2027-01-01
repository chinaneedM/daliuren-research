import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["sanyin-guichou-3367","sanyin-age-3368","sanyin-calendar-3369","sanyin-coupled-3370"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class SanyinCoupled(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_positions(self):
        a=self.x['癸丑4']['cases']['子卯A']
        self.assertEqual((a['q'],a['yearTop'],a['seq']),('申','戌','白阴蛇'))
        self.assertTrue(a['both'] and a['yearOK'])
        self.assertFalse(a['opposed'] or a['lifeOK'])
        self.assertFalse(self.x['癸丑5']['cases']['亥卯A']['main'])
        self.assertFalse(self.x['癸丑4']['cases']['亥寅A']['main'])

    def test_birth(self):
        self.assertEqual({k[1] for k,v in self.y.items() if v['fixed']},set('卯未'))
        self.assertEqual({k[1] for k,v in self.y.items() if v['xun']},set('丑卯巳未酉亥'))
        self.assertEqual(sum(len(v['fixed']) for v in self.y.values()),50)
        self.assertEqual(sum(len(v['xun']) for v in self.y.values()),50)

    def test_calendar(self):
        self.assertEqual(len(self.z),30)
        self.assertEqual([sum(1 for v in self.z.values() if v['full'] and v['people'][mode])
                          for mode in ['fixed','xun']],[7,17])
        d=self.z['2003-02-09']
        self.assertTrue(d['full'] and d['lunarDay']==9)
        self.assertTrue(all(['壬申','男',12] in a for a in d['people'].values()))
        self.assertEqual(len(self.z['2025-02-13']['people']['xun']),2)
        self.assertTrue(self.z['1921-02-19']['sameDay'])
        self.assertFalse(self.z['1991-02-12']['monthOne'] or self.z['2001-02-19']['inside'])

    def test_month_link(self):
        for offset,a,b,c in [('0',72,28,38),('1',78,31,36)]:
            d=self.w['totals'][offset]
            self.assertEqual((d['all'],d['main'],d['both'],d['jointYears']),(8640,a,b,c))
        self.assertEqual(self.w['hits']['癸丑4/1/卯'],[1,'子','戌未辰','白阴蛇','死死死','丑辰未戌'])
        self.assertEqual(self.w['hits']['癸丑4/12/卯'][4],'囚囚囚')
