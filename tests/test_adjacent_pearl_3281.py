import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["adjacent-proof-3281","adjacent-tables-3282","pearl-three-3283","four-builds-3284"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Adjacent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_first(self):
        for j,absent,count in [('12','子卯巳戌',50),('2','寅辰酉亥',54)]:
            d=self.x[j]
            self.assertEqual(''.join(d['miss']),absent)
            self.assertEqual(sum(v['adjacent'] for v in d['rows'].values()),count)
            for x,r in d['miss'].items():
                self.assertFalse(r['localEither'])
                self.assertEqual(r['candidates'],['庚辰12'] if x=='巳' else [])
        a=self.x['12']['rows']
        self.assertEqual(a['庚辰12']['keep'],'午')
        self.assertEqual(a['丁卯12']['depths'],{'申':1,'辰':1})
        self.assertEqual(a['丁卯12']['w'],'辰巳午')

    def test_six(self):
        for n,v in self.y.items():
            self.assertEqual(v['scanned'],720)
            self.assertEqual(len(v['hits']),{'K':95,'T':84}.get(n,104))
            self.assertEqual(len(v['differences']),dict(K=9,T=21,D=1).get(n,0))
            self.assertEqual({r['w'] for r in v['hits'].values()},
                             {r['w'] for d in self.x.values() for r in d['rows'].values() if r['adjacent']})
            self.assertEqual(sum(r['oneQuarter'] for r in v['hits'].values()),dict(K=37,T=32).get(n,41))
            for k,r in v['hits'].items():
                self.assertEqual(k[2:],'2' if r['step']==-1 else '12')

    def test_pearl(self):
        a=self.z['rows']
        self.assertEqual(set(a),set(Z['LOC']))
        for v in self.z['scope'].values():
            self.assertEqual(v['pearl'],{k:r['w'] for k,r in a.items()})
        self.assertEqual(sum(v['titleNamesThree'] for v in a.values()),10)
        self.assertEqual(a['乙酉12']['position'],2)
        for k,v in a.items():
            self.assertEqual(v['wonder'],dict(子='丑',戌='丑',申='子',午='子',辰='亥',寅='亥')[v['start'][1]])
        for m,keys in [('fixed',[]),('continuous',['己酉12','乙卯2']),('decan',['己卯2'])]:
            self.assertEqual({k for k,v in a.items() if v['matched'][m]},set(keys))
        self.assertEqual([k for k,v in self.z['diagram'].items() if v['lessons'] and v['dayGenerals']],['乙酉12'])

    def test_builds(self):
        self.assertFalse(self.w['actual'] or self.w['free'])
        self.assertEqual(len(self.w['control']),26)
        v=self.w['examples']
        self.assertEqual(v['乙巳5']['missing'],{'上':'巳','传':'子申','上与日支':'','上与传':''})
        self.assertFalse(v['甲子2']['missing']['上'])
        self.assertEqual([k for k,r in v.items() if not r['returning']],['乙巳5'])
