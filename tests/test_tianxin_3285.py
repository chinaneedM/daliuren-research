import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["four-lessons-scope-3285","four-build-order-3286","four-build-month-3287","four-build-calendar-3288"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Tianxin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_lesson_scope(self):
        self.assertEqual(self.x['cases']['乙巳5']['locations']['巳'],['3下'])
        self.assertEqual(self.x['bounds']['上'],[220,7905,540])
        self.assertEqual(self.x['bounds']['课'],[720,63065,10620])
        self.assertEqual(self.y['assignments']['乙巳5'],['1234'])
        self.assertNotIn('1234',self.y['assignments']['甲子2'])
        self.assertEqual(self.y['assignments']['癸酉5'],['2413','3412'])

    def test_order(self):
        for n,d in self.y['cycles'].items():
            self.assertEqual({k for k,v in d.items() if v['monthSum']==1},{'丙寅1','戊寅1'})
            self.assertEqual(sum(v['cycle'] and v['ordinary'] and v['monthSum']==2 for v in d.values()),
                             dict(K=8,T=7,D=10,F=10,S=9,Y=9)[n])
            for k,v in d.items():
                if v['ordinary']:
                    self.assertEqual(v['general'],v['four'][1])
                    self.assertEqual(v['monthSum']%2,0)
                    if v['cycle'] and v['monthSum']==2:
                        self.assertIn(v['four'],['巳丑酉巳','酉丑巳酉'])

    def test_hour(self):
        # Independent direction. Sweep all month-hour pairs for each plate.
        for c in (1,2):
            h=self.z[str(c)]['hist']
            count={k:[0]*4 for k in ('上','课','传','顺课')}
            for k,b,u,x,t in Z['entries']():
                d=1-int(k[2:])
                for m in Z['Z']:
                    general=Z['Z'][(c-Z['Z'].index(m))%12]
                    hour=Z['move'](general,-d)
                    for y in Z['Z']:
                        f=y+m+k[1]+hour
                        j=len(set(f))-1
                        for name,domain in [('上',u),('课',u+k[1]),('传',t['S'])]:
                            count[name][j]+=int(set(f)<=set(domain))
                        count['顺课'][j]+=int(y==u[0] and m in u[:2] and hour in u[2:])
            for name,row in count.items():
                self.assertEqual(h[name],row)

    def test_modern(self):
        for iso,day,j in [('1990-01-08','癸酉5',2),('2031-01-24','甲子2',1),('2044-08-24','乙巳5',1)]:
            v=self.w[iso]
            self.assertEqual(v['byMiddle'],j)
            self.assertEqual(v['variants'][str(j)]['key'],day)
            self.assertTrue(v['variants'][str(j)]['lesson'])
            self.assertFalse(v['variants'][str(3-j)]['lesson'])
        self.assertEqual(len(self.w['1990-01-08']['variants']['2']['covered']),6)
