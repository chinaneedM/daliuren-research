import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["fresh-old-3447","end-control-3448","season-endpoints-3449","jie-positions-3450"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Fresh(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_fresh(self):
        c={k:v for k,v in self.x.items() if 'S' in v['table'] and v['stem']}
        self.assertEqual((len(c),sum(v['yang'] for v in c.values())),(106,69))
        self.assertEqual({k for k,v in c.items() if not v['yang'] and k[0]=='甲'},{'甲午6酉','甲寅6酉'})
        self.assertNotIn('甲寅2子',c)

    def test_direction(self):
        c=[v for v in self.y.values() if 'S' in v['table']]
        self.assertEqual([sum(v['upper']==p for v in c) for p in '初末无'],[92,122,186])
        r=self.y['壬申9未亥卯昼']
        self.assertEqual([r[q] for q in ('upper','own','ground')],['末','初','无'])

    def test_seasonal(self):
        rows=self.z['rows']
        self.assertEqual(sum(self.z['tally'].values()),7200)
        c={k:v for k,v in rows.items() if v['upper']=='逆顺'}
        self.assertEqual((len(c),len({k[:-1] for k in c})),(406,314))
        for k,v in self.y.items():
            if 'S' in v['table'] and v['upper']!='无':
                self.assertEqual(sum(k+s in c for s in '木火土金水'),2 if v['upper']=='初' else 1)

    def test_quotes(self):
        self.assertEqual(self.w['貞吉']['exact'],[2,4])
        self.assertEqual(self.w['小人用壯貞厲羝羊觸藩羸其角']['ordered'],[3])
        self.assertEqual(self.w['輿說輻']['ordered'],[])
        self.assertEqual([self.w[q]['exact'] for q in ('不出門庭凶','甘節吉')],[[2],[5]])
