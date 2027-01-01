import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["soul-months-3363","soul-headings-3364","jimao-tiger-3365","yihai-loss-3366"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class SoulMonths(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_tables(self):
        self.assertEqual(self.x['coincide'],[3,6,9,12])
        self.assertEqual(self.x['comp']['游魂飞魂'],list(range(1,13)))
        self.assertEqual(self.x['comp']['丧车丧魂'],[])
        self.assertEqual(self.x['comp']['伏殃课经伏殃'],[])
        self.assertEqual(self.x['months'][-1]['天鬼'],'？')

    def test_titles(self):
        def hits(k):
            return [r['m'] for r in self.y[k]['cases'] if r['extra'] and r['flyIn']]
        self.assertEqual(hits('戊辰8'),[])
        self.assertEqual(hits('乙亥10'),[9,12])
        self.assertEqual(hits('己卯5'),[])
        self.assertEqual(hits('庚午11'),[10,12])

    def test_seasons(self):
        self.assertEqual(self.z['strict'],[9])
        self.assertEqual(self.z['loose'],[1,5,9])
        for m,expected in [(5,('卯','未',True,'休')),(11,('未','亥',False,'囚'))]:
            c=[v for v in self.z['configs'] if v['m']==m]
            self.assertEqual(len(c),3)
            self.assertEqual({(r['z'],r['y'],r['flyTiger'],r['state']) for r in c},{expected})

    def test_diagram(self):
        self.assertEqual(self.w['match'],['乙亥5'])
        self.assertEqual(set(self.w['initials']),{'乙亥5','乙亥9','乙亥10'})
        v=self.w['rows']['乙亥5']
        self.assertEqual(v['yearTiger'],'未')
        self.assertTrue(v['chapterCart'] and not v['oldCart'])
        self.assertEqual(v['fixedHour']['C']['z'],'卯')
