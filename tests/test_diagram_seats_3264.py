import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["shen-over-hai-3264","repeated-geng-chart-3265","gengzi-seats-3266","virtue-and-penalty-3267"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class DiagramSeats(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_direction(self):
        for key,n in [('申亥',11),('亥申',10)]:
            self.assertEqual(len(self.x[key]['hits']),n)
            for b in self.x[key]['books'].values():
                self.assertFalse(b['examples'])
            self.assertEqual(self.x[key]['books']['S']['counts']['临'],n)

    def test_repeated(self):
        self.assertEqual(list(self.y['upperMatches']),['庚子3'])
        a,b=self.y['chart']['庚子3'],self.y['chart']['庚午3']
        self.assertEqual([a['slots'],b['slots']],[[],[3,4]])
        self.assertEqual(a['transGenerals'],b['transGenerals'])
        self.assertEqual([a['flags']['mask'],b['flags']['mask']],['012','000'])

    def test_gengzi(self):
        self.assertEqual(self.z['fits'],{'文':['庚子12'],'图':['庚子2'],'共':[]})
        for j,w,s in [(12,'寅卯辰','寅未'),(2,'戌酉申','辰酉')]:
            c=self.z['all']['庚子'+str(j)]
            self.assertEqual(set(c['trans'].values()),{w})
            self.assertEqual(c['seats'],s)

    def test_day_pairs(self):
        self.assertEqual(self.w['agreement'],{'0':384,'1':576,'2':288,'3':48})
        self.assertEqual([d['general'] for d in self.w['cases'].values()],[['亥'],['午'],['亥']])
        self.assertEqual(sum(v[-1] for v in self.w['profile'].values()),5)
        self.assertEqual(len(set(self.w['surviving'])),48)
