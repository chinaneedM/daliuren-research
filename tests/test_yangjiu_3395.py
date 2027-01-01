import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["yangjiu-path-3395","yangjiu-clamp-3396","yangjiu-battle-3397","yangjiu-tombs-3398"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Yangjiu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_examples(self):
        self.assertEqual(set(self.x['examples']),{'己巳1','丙子6','辛酉8'})
        self.assertEqual(self.x['examples']['辛酉8']['gods']['A'][0],'蛇空后')
        self.assertTrue(all(v['both']==0 for v in self.x['totals'].values()))

    def test_clamp(self):
        for v in self.y['totals'].values():
            self.assertEqual(v['all'],sum(v[z] for z in '兄财鬼子父'))
            self.assertEqual((v['玄'],v['后']),(8,8))
        self.assertEqual([self.y['rows'][k+'6夜']['role'] for k in ('壬午','丙辰','甲辰','庚辰')],list('财兄子鬼'))

    def test_battles(self):
        self.assertEqual([self.z['rows']['乙丑9'+i]['full'] for i in '昼夜'],[['inner'],['outer']])
        self.assertTrue(all(t['multiple']==4 for t in self.z['totals'].values()))
        self.assertEqual({k for k,v in self.z['rows'].items() if len(v['full'])>1},
                         {'乙'+z+'8昼' for z in '丑卯亥巳'})

    def test_void(self):
        c=self.w['counts']
        self.assertEqual((c['sit'],c['cover'],c['same'],c['twoUpper'],c['twoEither']),(13,13,4,1,1))
        self.assertEqual({k for k,r in self.w['rows'].items() if len(set(r['tomb']))==2 and r['hits']['A']},
                         {'甲申8','庚寅8'})
        self.assertEqual(self.w['rows']['丙寅8']['reverse'],'丙寅6')
