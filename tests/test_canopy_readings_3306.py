import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["canopy-diagram-3306","canopy-day-list-3307","canopy-carriage-3308","canopy-calendar-3309"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Canopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_diagram(self):
        self.assertEqual(self.x['shifts'],[9])
        self.assertEqual(self.x['words']['卯午子']['follows'],[])
        self.assertFalse(self.x['words']['卯午子']['listedIn'])
        self.assertEqual(self.x['charts']['甲子4']['generals'][0],'青朱后')
        for k,w in [('己酉4','午卯子'),('己酉3','卯丑亥')]:
            self.assertEqual(set(self.x['charts'][k]['readings'].values()),{w})

    def test_days(self):
        self.assertEqual(self.y['before'],self.y['listed'])
        self.assertEqual(len(self.y['derived']),20)
        for k,r in self.y['derived'].items():
            self.assertEqual({r['calculated']['w']},set(r['tables'].values()))
        for n,d in self.y['tables'].items():
            self.assertEqual([k[:-1] for k in d['full']],[k for k in self.y['listed'] if k!='戊子'])
            self.assertEqual(len(d['reverse']),6)
            self.assertFalse(d['reverseFull'])
        self.assertEqual(self.y['derived']['戊子4']['calculated']['depths'],{'寅':5,'午':2})

    def test_horse(self):
        rows=self.z['exact']
        self.assertEqual(len(rows),8)
        self.assertEqual({k for k,r in rows.items() if r['qi'] and r['yi']},{'丁酉4','庚子4'})
        self.assertEqual(rows['甲子4']['dayWonder'],'初')
        names=[(k,t,v['carriers']) for k,r in rows.items() for t,v in r['generals'].items() if v['carriers']]
        self.assertEqual(len(names),5)
        self.assertEqual(sum(c=='午' for _,_,c in names),3)
        self.assertFalse(any('卯' in c for _,_,c in names))
        self.assertEqual(sum(rows[k]['mask']=='000' for k,t,c in names),3)
        self.assertEqual([m for m,r in self.z['months'].items() if r['horse']=='午'],['1','7'])

    def test_lunar(self):
        a=self.w['counts'].values()
        self.assertEqual([sum(v[key] for v in a) for key in ['days','included','hours','节','中','朔']],
                         [117,109,136,11,0,0])
        self.assertEqual(sum(v['yinOrHe'] for v in self.w['hits'].values()),6)
        self.assertTrue(all(len(v['same'])==6 and len(set(v['labels']))<4 for v in self.w['hits'].values()))
        controls=self.w['controls']
        self.assertEqual([controls[t][1]['g'] for t in ['2016-02-12','2026-08-18']],['青朱后','蛇勾白'])
        self.assertEqual([v['w'] for v in controls['2026-04-14']],['酉子卯','寅午戌'])
