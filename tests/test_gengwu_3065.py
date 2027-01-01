from pathlib import Path
import json
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
NAMES=['xing-orders-3064','gengwu-fire-3065','gengwu-arch-3066']
X,F,A=[runpy.run_path(str(ROOT/'research'/(name+'-r1.py'))) for name in NAMES]


class Gengwu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.f,cls.a=X['audit'](),F['audit'](),A['audit']()

    def test_records(self):
        for name,record in zip(NAMES,(self.x,self.f,self.a)):
            self.assertEqual(record,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_orders(self):
        x=self.x
        self.assertEqual(set(x['constant_step']),set('寅巳申 申巳寅 未戌丑 丑戌未'.split()))
        self.assertEqual((x['common_complete'],x['common_hits'],len(x['readings'])),(621,51,57))
        self.assertEqual(sum(all(w in X['LIST'] for w in t) for t in x['readings'].values()),48)
        self.assertEqual(x['readings']['乙未10'],['未戌丑','□□□']+['未戌丑']*4)
        self.assertNotIn('乙卯10',x['readings'])
        self.assertEqual(x['readings']['己未1'][2],'未丑亥')
        for day in '甲辰 甲午 甲戌'.split():
            self.assertEqual(x['readings'][day+'4'],['申巳寅']*6)
        for n,t in X['tables']().items():
            self.assertEqual(len(t),720)
            for k,s in t.items():
                hit=any(sorted(s)==sorted(w) for w in ('申巳寅','未戌丑'))
                self.assertEqual(hit,k in x['readings'] and x['readings'][k][x['book_order'].index(n)] in X['ALL'])

    def test_fire(self):
        rows=self.f['rows']
        self.assertEqual([k for k,r in rows.items() if r['wu_seat']=='申'],['庚午3'])
        self.assertEqual([k for k,r in rows.items() if r['wu_seat']=='未'],['庚午2'])
        self.assertEqual([(k,w,g) for k,r in rows.items() for w,t in r['variants'].items()
                          for g,c in t.items() if c['fire_count']>=5],[('庚午2','午巳辰','未')])
        b=rows['庚午2']['variants']['午巳辰']
        self.assertTrue(b['未']['over_stem'])
        self.assertFalse(b['丑']['over_stem'])
        self.assertEqual([b[g]['marks'] for g in '丑未'],['青勾六','蛇朱六'])
        self.assertEqual(rows['庚午3']['depths'],{'午':4,'寅':6})
        c=rows['庚午3']['variants']
        self.assertEqual(c['午辰寅']['未']['marks'],'蛇六青')
        self.assertTrue(c['午辰寅']['未']['tail_wood_feeds_first'])
        self.assertFalse(c['寅子戌']['未']['tail_wood_feeds_first'])
        self.assertTrue(rows['庚午5']['variants']['戌午寅']['丑']['fire_triad'])

    def test_ground(self):
        hits={(k,w):t['earth'] for k,r in self.a.items() for w,t in r['variants'].items() if t['earth']}
        self.assertEqual(hits,{('庚午3','午辰寅'):['初中'],('庚午11','申戌子'):['初中'],
                               ('庚午12','戌未酉'):['中末']})
        self.assertFalse(any(t['heaven'] for r in self.a.values() for t in r['variants'].values()))
        for k,r in self.a.items():
            for s,t in r['variants'].items():
                self.assertEqual(''.join(F['shift'](x,1-int(k[2:])) for x in t['seats']),s)
