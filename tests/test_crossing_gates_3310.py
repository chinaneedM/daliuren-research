import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["crossing-gates-3310","crossing-scope-3311","crossing-stipend-3312","crossing-punishment-3313"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Gates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_direct_contrast(self):
        a=self.x['乙巳9']
        self.assertEqual(set(a['readings'].values()),{'酉丑巳'})
        self.assertEqual(a['profiles']['A'],['六后白','蛇青玄'])
        self.assertEqual([k for k,w in a['allNobles'].items() if w[::2]=='六后'],['午'])
        self.assertEqual(a['crossed'],[True,True])
        self.assertEqual(self.x['乙巳5']['crossed'],[False,False])
        self.assertEqual(self.x['丁酉4']['profiles']['A'],['白勾蛇','玄空六'])

    def test_gate_coverage(self):
        self.assertEqual(len(self.y['night']),14)
        for n,c in self.y['stats'].items():
            self.assertEqual(c['bothPairs'],0)
            self.assertEqual((c['both'],c['strict']),(4,2))
            self.assertEqual(c['union'],c['direct']+c['four']-c['both'])
            self.assertEqual(c['direct'],18 if n in 'SY' else 16)
            self.assertFalse([k for k,v in self.y['rows'].items() if k.endswith('夜') and n in v and v[n][2]])
        self.assertEqual(self.y['rows']['乙巳9昼']['S'],['酉丑巳','六后白','支',False])

    def test_daily_lu(self):
        self.assertEqual(len(self.z['empty']),10)
        self.assertFalse(set(self.z['empty'].values())&Z['M'])
        for v in self.z['stats'].values():
            self.assertEqual(v['notVoid'],v['any'])
            self.assertEqual(v['stem'],0)
            self.assertEqual(v['unique'],v['upper']+v['any']-v['both'])
            self.assertEqual(v['any']-v['real'],4)
        self.assertEqual(self.z['rows']['辛酉4']['where'],'甲')

    def test_pair_scopes(self):
        for k,v in self.w['rows'].items():
            self.assertEqual(v['checks']['transfer']['br'],len(set(v['w']))==3)
            self.assertEqual(v['checks']['lessons']['both'],not k.endswith('7'))
            self.assertTrue(v['checks']['transfer']['opp'])
        self.assertEqual(self.w['kin']['S'],{'父子':8,'父-':13,'-子':12,'--':11})
        row=self.w['rows']['戊子10']
        self.assertEqual((row['parent'],row['child']),('午','酉'))
