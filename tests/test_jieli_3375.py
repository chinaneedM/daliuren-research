import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["jieli-inventory-3375","jieli-directions-3376","jieli-jiazi-3377","jieli-endpoints-3378"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Jieli(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_inventory(self):
        self.assertEqual(len(self.x),32)
        self.assertEqual(sum(v['printed'] for v in self.x.values()),19)
        self.assertEqual(sum(v['printed'] and v['home'] for v in self.x.values()),8)
        self.assertEqual({k for k,v in self.x.items() if v['distinct']==4 and not v['printed']},
                         {'壬子7','癸未2','辛丑12'})

    def test_direction(self):
        self.assertEqual(len(self.y),15)
        self.assertTrue(self.y['癸巳2']['upperHits'] and self.y['辛丑11']['lowerHits'])
        self.assertEqual(sum(v['upperHits'] for v in self.y.values()),9)
        self.assertTrue(all(v['upperHits'] or v['lowerHits'] or v['distinct']==3 for v in self.y.values()))

    def test_jiazi(self):
        self.assertEqual([p for p,v in self.z['readings'].items() if v['lowerHits']],['子寅','寅子'])
        self.assertEqual([sum(a['matches'] for a in m.values()) for m in self.z['ages'].values()],[60,6])
        self.assertFalse(any(a['asLives'] for m in self.z['ages'].values() for a in m.values()))

    def test_endpoints(self):
        self.assertEqual(sum(self.w['counts'].values()),1728)
        self.assertEqual(self.w['counts']['克同同'],56)
        self.assertEqual(self.w['sample']['午子亥巳']['relation'],'克同同')
        self.assertEqual(self.w['sample']['酉亥寅辰']['relation'],'生生生')
        self.assertEqual({k:v for k,v in self.w['stamps'].items() if v},{'MmMm':['午子'],'MfFm':['酉亥']})
