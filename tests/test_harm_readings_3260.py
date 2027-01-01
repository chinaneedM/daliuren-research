import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["rescue-parallel-3260","paired-harms-3261","harm-use-3262","bingzi-rescue-3263"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class HarmReadings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_text(self):
        d=self.x['differences']
        self.assertEqual([d['AB'],d['JT'],d['WJ']],[[],[],['凶有救']])
        self.assertEqual([len(d[k]) for k in ('AW','AJ')],[6,7])

    def test_routes(self):
        self.assertEqual(self.y['distribution'],{'生':4,'受生':4,'克':2,'受克':2})
        self.assertEqual(len(self.y['control']),26)
        for a,v in self.y['rows'].items():
            self.assertEqual(self.y['rows'][v['harm']]['harm'],a)

    def test_axis(self):
        self.assertEqual(self.z['grid'],{'无':610,'干':50,'支':50,'干支':10})
        for name,v in self.z['books'].items():
            self.assertEqual(set(v['axisExceptions']),{'乙未2','甲辰10'} if name=='Y' else {'乙未2'})
            self.assertEqual(v['counts']['任端发用'],v['counts']['临上发用']+v['counts']['下位同支发用'])
            if name in 'SY':
                self.assertEqual([v['counts'][k] for k in ('直临','临上发用','任端发用')],[110,21,32])
            for b,x,h,w,tags in v['cases'].values():
                if '下位同支发用' in tags:
                    self.assertIn('初中害',tags)
                if '临上发用' in tags:
                    self.assertNotIn('初中害',tags)

    def test_bingzi(self):
        self.assertEqual(set(self.w['records'].values()),{'子未寅'})
        self.assertEqual(self.w['depth']['depths'],{'子':4,'寅':4})
        self.assertEqual(self.w['lessonGenerals'][0],'蛇常常六')
        a,b=self.w['variants'].values()
        self.assertEqual([a['mask'],b['mask']],['000','012'])
        self.assertIn('任端发用',a['tags'])
        self.assertNotIn('临上发用',a['tags'])
        self.assertIn('另支发用',b['tags'])
        self.assertEqual(b['w'],'寅酉辰')
