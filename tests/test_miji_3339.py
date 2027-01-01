import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["miji-biyong-3339","tianyu-hills-3340","tianyu-homes-3341","tianyu-audit-3342"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Miji(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_same_two(self):
        for k in ['甲申8','甲寅8']:
            v=self.x[k]
            self.assertEqual(v['lessons'][:2],['未甲','子未'])
            self.assertEqual(v['compared'],'子巳戌')
            self.assertEqual(v['firstListed'],'未子巳')
            self.assertEqual(v['tables']['S'],v['compared'])

    def test_hills(self):
        source=self.y['source']
        self.assertEqual([v['month'] for v in source if not v['confirmed']],[9,12])
        self.assertTrue(all(x['burial']==x['seasonTomb'] for x in source))
        r=self.y['rows']
        counts=[sum(x[q] for a in r.values() for x in a.values()) for q in
                ['day','oppositeDay','season','seasonBurial','dayAny','seasonAny','seasonBurialAny']]
        self.assertEqual(counts,[6,12,8,9,20,30,29])
        self.assertFalse(r['春']['乙酉8']['seasonAny'])
        self.assertTrue(r['秋']['乙丑8']['seasonAny'])

    def test_generalization(self):
        for g,n,q in [('孟',36,'生'),('仲',48,'同'),('季',12,'受克')]:
            a=[v for v in self.z.values() if v['group']==g]
            self.assertEqual(len(a),60)
            self.assertEqual(sum(v['relation']==q for v in a),n)

    def test_independent(self):
        self.assertEqual((self.w['tianhuo'],self.w['tianyu']),(192,180))
        self.assertEqual([self.w['counts'][g]['weak'] for g in '孟仲季'],[94,107,103])
        self.assertEqual(set(self.w['strict']),{k+s for k in ['乙酉8','辛卯2','辛酉2'] for s in '春冬'})
