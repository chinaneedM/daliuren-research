import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["jianchuan-names-3439","six-yang-ghost-3440","five-pairs-3441","seasonal-earth-3442"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Jianchuan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_titles(self):
        g=[o for o in self.x.values() if o['names']]
        self.assertEqual(len(g),85)
        for n,count in zip('KTDFSY',[64,66,70,72,66,66]):
            self.assertEqual(sum(v['match'] for o in g for v in o['words'].values() if n in v['tables']),count)
        self.assertEqual(self.x['丁亥11']['words']['酉亥丑']['tag'],'凝阴')

    def test_ghost(self):
        self.assertEqual([k for k,v in self.y.items() if v['link']=='财鬼脱' and v['six']],['甲午3戌申午'])
        self.assertTrue(self.y['甲午3戌申午']['help_first'])
        self.assertEqual(self.y['甲辰3戌申午']['missing'],'辰')
        self.assertEqual(self.y['甲午3寅子戌']['link'],'比生财')

    def test_pairs(self):
        self.assertEqual(sum(self.z['by_hits'].values()),120)
        self.assertEqual(self.z['every_target'],['庚壬甲丙戊'])
        self.assertEqual(len(self.z['either_way']),2)
        self.assertEqual([a for a,v in self.z['cases'].items() if v['equals']],['乙庚'])
        self.assertEqual(self.z['cases']['丁壬']['partner'],'水')

    def test_seasons(self):
        self.assertEqual(set(self.w['coarse'].values()),{72})
        self.assertEqual(self.w['fine'],dict(木=67,火=65,土=94,金=67,水=67))
        self.assertEqual(sum(o['overlap'] for o in self.w['rows'].values()),298)
        self.assertEqual(sum(o['aligned'] for o in self.w['rows'].values()),298)
        self.assertEqual(sum(self.w['rows'][s]['fine']['土'] for s in '辰戌丑未'),72)
