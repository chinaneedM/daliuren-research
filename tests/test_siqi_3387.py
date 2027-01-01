import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["liqiu-hour-3387","siqi-gang-3388","siqi-seats-3389","siqi-recovery-3390"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Siqi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_clock(self):
        self.assertEqual([v['position'] for v in self.x.values()],['before','after','after'])
        for key,m in [('1969',74),('1992',867)]:
            v=self.x[key]
            self.assertEqual(v['fixedEight'],m)
            self.assertTrue(v['span'][0]<m<v['span'][1])

    def test_seats(self):
        self.assertEqual(self.y['totals']['S']['direct'],31)
        rows=self.y['rows']
        self.assertEqual({k for k,v in rows.items() if v['tables']['K'][0]=='辰'
                          and not v['gangUp']},{'戊午9','戊戌9'})
        self.assertEqual([rows[k]['gangTriple'] for k in ('甲子9','辛未3','丙午11')],[[1],[2],[]])

    def test_kin(self):
        c=self.z['counts']
        self.assertEqual([c[x] for x in ('relative','agree','kin','kinWang','soilClassTomb')],[144,144,96,48,12])
        self.assertEqual([self.z['rows']['丙子'+i]['seat'] for i in ('11','3','7')],list('寅午戌'))

    def test_completion(self):
        self.assertEqual(len(self.w),58)
        self.assertEqual([v['totals']['differentPairs'] for v in self.w['辛未3'].values()],[2080,388,3100])
        self.assertEqual(self.w['甲子9']['vol3']['siHours'],'丑')
        self.assertEqual(self.w['丙午11']['vol6']['siYearsOnly'],2)
