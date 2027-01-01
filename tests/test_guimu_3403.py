import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["guimu-polarity-3403","guimu-cross-3404","guimu-renxu-3405","guimu-datong-3406"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Guimu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_both(self):
        s=self.x['totals']['S']
        self.assertEqual([s['stem'+k] for k in ('both','sameBoth','direct','sameDirect')],[12,7,7,3])
        self.assertEqual({k for k,v in self.x['rows'].items() if all(v['branch'].values())},{'甲子9','戊子9','庚子9'})

    def test_direction(self):
        self.assertEqual([self.y['counts'][k] for k in ('crossUp','crossDown','common')],[11,11,2])
        for k,h in [('甲申2','crossUp'),('甲申12','crossDown')]:
            self.assertTrue(self.y['rows'][k]['flags'][h])
        self.assertEqual(self.y['rows']['壬申8']['gods'][1],'后空蛇')

    def test_gates(self):
        self.assertEqual(set(self.z['tables'].values()),{'午丑申'})
        self.assertEqual(self.z['supports']['A']['gates'][0],'蛇白')
        self.assertEqual(self.z['gates']['mask'],'00')
        for i,m in enumerate(['fixed','xun']):
            self.assertEqual([len(v) for v in self.z['groups'][m]['shared'].values()],[0,0,5*(1-i),0])

    def test_ming(self):
        self.assertEqual(len(self.w),24)
        for m in ('datong','shoushi'):
            self.assertEqual([int(k) for k,v in self.w.items() if v['models'][m]['both']=='full'],
                             [1548,1560,1572,1584,1596])
        self.assertEqual(self.w['1572']['lunar']['daysBefore'],-4)
        self.assertEqual(self.w['1608']['models']['datong']['offsets'][1],1.794375)
