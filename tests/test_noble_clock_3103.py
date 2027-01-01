import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['noble-clock-3103','noble-prison-3104','noble-both-3105','noble-joint-3106']
M,P,B,J=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Clock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m,cls.p,cls.b,cls.j=[x['audit']() for x in [M,P,B,J]]

    def test_replay(self):
        for obj,n in zip([self.m,self.p,self.b,self.j],FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_hours(self):
        self.assertEqual(self.m['choices']['丑未'],['卯辰巳午未申'])
        self.assertEqual(self.m['crossed']['甲']['9'],'酉卯')
        self.assertEqual(sum(bool(v) for v in self.m['void'].values()),6)
        for p,rev in [('A',''),('B','庚'),('C','甲')]:
            rows=self.m['orders'][p]
            self.assertEqual(len(rows),6)
            for g in '甲戊庚':
                self.assertEqual(rows[g+'巳']['signs'],('逆' if g==rev else '顺')*12)

    def test_prison(self):
        for profile in 'ABC':
            d=self.p[profile]
            self.assertEqual(d['prison'],{'余':196,'身':24,'宅':20})
            self.assertEqual(d['broad'],{'余':152,'身':48,'宅':40})
            self.assertEqual(len(d['conflict']),44)
        t=self.p['observed']
        self.assertEqual(t['乙丑11']['seats'],'戌午')
        self.assertEqual(t['庚戌10']['seats'],'戌辰')
        self.assertEqual(self.p['A']['rows']['甲夜']['stage'],'墓')
        self.assertNotEqual(self.p['C']['rows']['甲夜']['stage'],'墓')

    def test_both(self):
        self.assertEqual(len(self.b['opposed']),7)
        self.assertEqual({k for k,v in self.b['red'].items() if v['stem']},{'甲2昼','己12夜','己8昼'})
        self.assertEqual({k for k,v in self.b['years'].items() if v=='忌支'},{'戊申','己酉'})
        self.assertEqual(sum(self.b['bird_noon'].values()),240)
        self.assertEqual(len(self.b['double']),40)
        self.assertEqual(self.b['double']['丁丑11']['mask'],'21')
        self.assertEqual(self.b['double']['丁丑10']['seats'],'申午')

    def test_joint(self):
        fw='子丑寅卯辰亥'
        self.assertEqual(list(self.j['accepted']),[fw])
        self.assertEqual(self.j['accepted'][fw]['days'],[M['DAY']])
        self.assertEqual(len(self.j['deletion']),11)
        self.assertEqual(self.j['deletion']['199丙昼午申白'],2)
        obs={k:J['facts'](k) for group in J['N']['GROUPS'].values() for k in group.split()}
        self.assertIsNone(J['solve'](fw.replace('丑',''),obs))
        del obs['199丙昼午申白']
        self.assertIsNotNone(J['solve'](fw.replace('丑',''),obs))
        self.assertIsNone(J['schedule']('丑未',fw.replace('丑','')))
