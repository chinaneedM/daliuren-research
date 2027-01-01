import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["guimu-shilu-3407","guimu-doors-3408","guihu-position-3409","wufen-generals-3410"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class TombDoors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_month_start(self):
        self.assertEqual([v['day'] for v in self.x.values()],[15,25,5,14,24])
        self.assertEqual([v['daysToNewYear'] for v in self.x.values()],[30,29,0,30,29])

    def test_doors(self):
        self.assertEqual([self.y['stats'][n]['snakeTiger'] for n in ['stem','branch','ten']],[72,44,36])
        keys={k for k,row in self.y['rows'].items() if k[:2] in Y['FOUR'] and len(row['stem']['first'])==6}
        self.assertEqual(keys,{'丁卯6夜','癸卯12夜'})
        self.assertEqual(self.y['stats']['stem']['fourBoth'],2)

    def test_two_graves(self):
        self.assertTrue(self.z['rows']['丙申11']['flags']['day'])
        self.assertTrue(self.z['rows']['丙申5']['flags']['self'])
        self.assertTrue(all(t['dayAndSelf']==t['both']==0 for t in self.z['totals'].values()))

    def test_generals(self):
        s=self.w['totals']['S']
        self.assertEqual([s[k] for k in ('tomb','noDing','narrow','narrowTwo')],[11,8,72,31])
        self.assertEqual({j for v in self.w['rows'].values() for j in v['gs']},set('青后蛇'))
        self.assertEqual(self.w['distribution']['S']['10'],84)
        for d in self.w['distribution'].values():
            self.assertEqual(sum(d.values()),495)
