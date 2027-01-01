import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["tiankou-turn-3347","tiankou-four-3348","luowang-pair-3349","tianwang-shehai-3350"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Tianwang(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_branch_only(self):
        for table in 'KTDFSY':
            self.assertEqual([k for k,v in self.x.items() if v['priorOverNew'] and
                              v['tests'][table] and v['tests'][table]['fits']],['甲午2'])
        self.assertEqual([k for k,v in self.x.items() if k[1]=='寅' and v['generalIfMao']=='戌'
                          and v['tests']['S']['fits']],['甲寅6'])

    def test_four_stars(self):
        a=self.y['allMasks']
        self.assertEqual(len(a),128)
        self.assertEqual([max(v[i] for v in a.values()) for i in (0,1)],[54,125])
        self.assertEqual(a['奎井张翼氐斗/心'],[21,100])
        self.assertTrue(all(v[0]<=v[1] for v in a.values()))

    def test_broken_plate(self):
        self.assertEqual(self.z['exact'],['甲辰6'])
        self.assertEqual([k for k in self.z['byTriple']['S'] if k[0]=='甲'],['甲午6','甲寅6'])
        for k,v in self.z['candidates'].items():
            self.assertFalse(v['checks']['triple'] and v['checks']['lessons'])
            self.assertEqual(v['checks']['generalsOnDerived'],v['checks']['lessons'])
        self.assertEqual(set(self.z['candidates']['甲辰6']['tables'].values()),{'午丑申'})

    def test_depth(self):
        self.assertEqual(self.w['matches'],['庚辰3'])
        self.assertEqual(len(self.w['variants']),8)
        for v in self.w['variants'].values():
            self.assertGreater(len(v['寅']),len(v['午']))
        a=self.w['rows']['庚辰3']
        self.assertEqual([a['rankFirst'],a['depthFirst']],['午','寅'])
        self.assertEqual([k for k,v in a['views'].items() if not v['both']],['S','Y'])
