import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['chain-void-3159','house-groups-3160','house-wedding-3161','house-tiger-3162']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class House(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_endpoints(self):
        self.assertEqual(len(self.x['cited']),16)
        for n,t in self.x['books'].items():
            for k,r in t.items():
                self.assertTrue(r['aligned'])
                mask=r['mask']
                self.assertEqual(mask=='000',mask[0]+mask[2]=='00')
                if k in self.x['cited']:
                    self.assertEqual(r['route'],'正')
            self.assertEqual(t['丙子10']['mask'],'120')
            self.assertEqual(t['丙寅10']['mask'],'012')

    def test_interpretation(self):
        a=self.y
        self.assertEqual(a['path']['depths'],dict(戌=4,子=5))
        for n,t in a['books'].items():
            self.assertEqual('甲辰5' in t,n=='F')
            self.assertEqual(t['乙酉12']['source'],'方')
            self.assertEqual(t['甲申9']['source'],'合')
            for k,tag in [('甲午2','弃'),('丙戌2','弃'),('丙寅2','卖')]:
                self.assertNotIn(k,t)
                self.assertEqual(a['prefix'][n][k]['test'],tag)

    def test_hosts(self):
        t=self.z
        self.assertEqual([sum(v[k] for v in t.values()) for k in ['branchOnStem','stemOnBranch']],[12,12])
        self.assertEqual({k for k,r in t.items() if r['stemOnBranch'] and r['branchOnStem']},{'庚寅7'})
        self.assertEqual({k for k,r in t.items() if r['branchOnStem'] and r['toUpper'] in ('生','受克')},
                         {'丙申10','丁酉11','己亥9','壬午6','戊子6','庚寅7','辛卯8'})

    def test_month_and_hour(self):
        t=self.w
        self.assertEqual({m for m,r in t['months'].items() if r['taboo']==r['aversion']},{'7'})
        self.assertFalse(any(r['branch']==r['aversion'] for r in t['months'].values()))
        self.assertEqual({k for k,v in t['queen'].items() if v['months']},{'壬子9昼','癸亥8昼','癸亥8夜'})
        self.assertEqual([sum(v['mask']==str(i) for v in t['tiger'].values()) for i in range(4)],[80,16,20,4])
