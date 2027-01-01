import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["kinship-matrix-3247","kinship-carriers-3248","parent-orientation-3249","wife-partner-3250"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class KinshipMatrix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_table_sizes(self):
        self.assertEqual([sum(len(v['roles']) for v in t.values()) for t in self.x.values()],[24,23,24,24,24])
        self.assertEqual(sum(v['normalized'] for t in self.x.values() for v in t.values()),20)
        self.assertEqual(self.x['丙丁']['巳']['roles'],{'丙':'兄姐'})

    def test_prediction(self):
        self.assertEqual({a:v for a,v in self.y['discrepancies'].items() if v},
                         {'丙丁':{'巳':{'missing':'庚','extra':''}}})
        self.assertEqual(sum(map(len,self.y['expected'].values())),24)
        for v in self.y['cells'].values():
            self.assertEqual(sum(x['branch'] for x in v),12)
            self.assertTrue(all(x['stem'] for x in v))

    def test_parent_contrast(self):
        for pair,expected in [('父 母',(10,6)),('祖 祖母',(10,6)),('男 女',(8,8))]:
            a=[v[p] for v in self.z.values() for p in pair.split()]
            self.assertEqual(tuple(sum(x[f] for x in a) for f in ('stemFits','signFits')),expected)
            self.assertTrue(all(x['elementFits'] for x in a))

    def test_partner_nonunique(self):
        a=[x for v in self.w.values() for x in v['items']]
        self.assertEqual(len(a),23)
        self.assertEqual(sum(x['signWealth'] for x in a),12)
        self.assertTrue(all(x['stemWealth'] for x in a))
        self.assertEqual(sum(x['partner'] for x in a),14)
        self.assertEqual(sum(x['partner'] and x['role']=='妻' for x in a),5)
        self.assertEqual([g for g,v in self.w.items() if v['byGeneration']!=v['record'][0]],['壬癸'])
        self.assertTrue(all(v['byGeneration']==v['byStep'][0] for v in self.w.values()))
