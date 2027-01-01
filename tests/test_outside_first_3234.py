import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["outside-first-3234","observed-outside-3235","last-feeds-3236","rescue-position-3237"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ExceptionalSources(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_selection(self):
        self.assertEqual(sum(self.x['counts'].values()),720)
        self.assertEqual(len(self.x['rows']),47)
        a={k:v['equal'] for k,v in self.x['rows'].items() if v['equal']}
        self.assertEqual(a,{'己巳12':'1','庚午12':'2','辛未12':'3','戊寅9':'2','癸未12':'3',
                            '辛卯4':'3','戊申12':'4','己未11':'13'})
        for k,w in [('丙辰12','亥午午'),('己未3','丑巳巳'),('己未11','酉酉酉')]:
            self.assertEqual(self.x['rows'][k]['w'],w)

    def test_transcription(self):
        for n,count,ok in zip('KTDFSY',[41,37,40,41,39,39],[45,44,47,46,47,47]):
            self.assertEqual(len(self.y[n]['outside']),count)
            self.assertEqual(self.y[n]['wordOK'],ok)
        self.assertEqual(set(self.y['F']['missing']),{'甲寅4'})
        self.assertEqual(set(self.y['F']['unexpected']),{'己未9','辛巳11','辛卯11'})
        self.assertEqual(set(self.y['S']['outside']),{k for k,v in self.x['rows'].items() if not v['equal']})

    def test_feeding(self):
        v=self.z['examples']['甲辰3']['trials']
        self.assertEqual([w for w,x in v.items() if x['helps']],['戌申午'])
        self.assertFalse(v['戌午申']['follows'])
        self.assertEqual(self.z['examples']['辛酉8']['trials']['未子巳']['mask'],'012')
        self.assertEqual(set(self.z['books']['S']),set('财鬼生同泄'))

    def test_rescue(self):
        a=self.w['examples']
        self.assertEqual(a['己丑11']['targets']['白'],['戌'])
        self.assertEqual(a['己丑11']['generals']['A'][0],'玄白青')
        self.assertEqual(a['乙酉3']['source'],'干末')
        self.assertEqual(a['乙酉3']['generals']['A'][1],'蛇六青')
        b=self.w['books']
        self.assertEqual(set(b['S']['课传'])^set(b['Y']['课传']),{'丁酉9'})
