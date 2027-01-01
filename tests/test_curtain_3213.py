import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["curtain-3213","bird-and-virtue-3214","return-to-lessons-3215","lead-and-follow-3216"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Curtain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_curtain(self):
        self.assertEqual(len(self.x),120)
        self.assertEqual({k for k,v in self.x.items() if v['match']},
                         set('己丑12昼 己巳8夜 乙丑5夜 乙酉9昼 辛丑5夜 辛酉9昼'.split()))
        self.assertEqual(sum(v['mask'] in '13' for v in self.x.values()),20)

    def test_bird(self):
        a=self.y['bird']
        self.assertEqual(sum(v['attacks'] for v in a.values()),324)
        self.assertEqual([sum(v[m] for v in a.values()) for m in ('ding','horse')],[168,36])
        self.assertEqual({k for k,v in a.items() if v['ding'] and v['horse']},
                         {'癸亥'+str(i)+'夜' for i in (1,2,9,10,11,12)})
        self.assertEqual(sum(v['branch']=='午' and k[0]=='己' for k,v in a.items()),36)
        for n in 'KTDFSY':
            self.assertEqual(sum(v['words'][n][0]==v['de'] for v in self.y['virtue'].values()),15 if n in 'SY' else 17)

    def test_return(self):
        self.assertEqual(len(self.z['endpoints']),10)
        self.assertEqual(self.z['endpoints']['丙寅6']['xy'],'子酉')
        self.assertEqual(sum(v['distinct']**3 for v in self.z['heart'].values()),7905)
        for n,qty in zip('KTDFSY',[130,118,129,131,132,132]):
            self.assertEqual(sum(v['fits'] for v in self.z['books'][n].values()),qty)
            self.assertTrue(self.z['books'][n]['辛亥2']['fits'])

    def test_bracketing(self):
        a=self.w['frames']
        self.assertEqual(len(a),120)
        self.assertEqual({k for k,v in a.items() if v['both']},set('丁酉11 丁巳9 癸亥9 癸卯11'.split()))
        for k,v in a.items():
            self.assertEqual(W['S']['shift'](v['low'],1-int(k[2:])),v['high'])
        for n,t in self.w['paths'].items():
            self.assertEqual(t['庚午11']['mid'][0],'未')
            self.assertEqual(t['庚午12']['mid'],['','未'])
            self.assertEqual(t['庚午3']['mid'][0]=='未',n in 'KTDF')
            self.assertTrue(all(t['庚辰8']['theft']))
            self.assertTrue(all(k[2:] in ('2','8') for k,v in t.items() if v['hand'] and v['forward']))
