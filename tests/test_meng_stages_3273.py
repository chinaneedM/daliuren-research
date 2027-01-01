import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["chart-edges-3273","meng-stages-3274","meng-four-3275","meng-nonuniform-3276"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class MengStages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_edges(self):
        self.assertEqual([k for k,rows in self.x['options'].items() if rows],['申1'])
        self.assertEqual(len(self.x['options']['申1']),6)
        self.assertEqual(self.x['pages']['481/5']['top'],'申酉戌亥')

    def test_stages(self):
        for d,kind,rel in [('3','生','受生'),('9','病','生')]:
            rows=self.y['ring'][d]
            self.assertEqual({v['stage'] for v in rows.values()},{kind})
            self.assertEqual(sum(v['relation']==rel for v in rows.values()),3)
        self.assertEqual(self.y['cases']['甲寅10']['gods'][1],'阴蛇阴蛇')
        self.assertEqual(self.y['cases']['丙申10']['links'],['生']*3)

    def test_equal_sequences(self):
        for n,v in self.z.items():
            self.assertEqual(len(v['aliases']),7 if n=='K' else 8)
            self.assertEqual(len(v['off']),2 if n=='K' else 3)
            self.assertEqual(v['counts']['逆'],v['counts']['病'])
        a=self.z['S']['rows']
        self.assertEqual({v[1] for v in a.values() if v[0]=='亥寅巳'},{'官','生','衰'})

    def test_exception(self):
        self.assertEqual(len(self.w['candidates']),40)
        self.assertEqual({k:v['stages'] for k,v in self.w['cases'].items()},
                         {'乙未3':'衰衰衰','辛未12':'带带带','癸未12':'带带带'})
        self.assertEqual(self.w['cases']['乙未3']['trans']['K'],'亥酉巳')
