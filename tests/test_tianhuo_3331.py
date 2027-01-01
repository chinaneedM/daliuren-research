import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["tianhuo-directions-3331","tianhuo-charts-3332","tianhuo-last-day-3333","tianhuo-terms-3334"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Tianhuo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_both_directions(self):
        a=self.x['counts']
        self.assertEqual([a[k] for k in ['both','reverseBoth','anyStem','either','mixed']],[24,24,120,192,0])
        self.assertEqual({k[0] for k,v in self.x['positive'].items() if v['flags']['paired']},set('甲丙庚壬'))
        self.assertEqual(self.x['patterns']['戊']['step'],-2)

    def test_examples(self):
        for d,k in [('甲申','甲申12'),('乙酉','乙酉11')]:
            v=self.y[d]
            self.assertTrue(all(q==[k] for q in v['solve'].values()))
            o=v['variants'][k]
            self.assertEqual(o['position'],[2])
            self.assertTrue(o['flags']['stem'])
            self.assertEqual(o['flags']['branch'],d=='甲申')
            self.assertEqual(o['hits']['oldBranch'],d=='乙酉')

    def test_first_and_second(self):
        g=self.z['groups']
        self.assertEqual([len(g['全'][a]['first']) for a in 'KTDFSY'],[6,1,6,6,7,7])
        self.assertEqual(len(g['全']['S']['second']),17)
        self.assertEqual(len(g['甲']['S']['second']),6)
        self.assertFalse(g['甲']['S']['inTriplet'])
        self.assertEqual(set(g['全']['S']['first'])-set(g['全']['D']['first']),{'癸卯3'})
        self.assertTrue(all(w=='亥酉未' for w in self.z['rows']['癸丑3']['tables'].values()))

    def test_windows(self):
        rows=self.w['rows']
        self.assertEqual(len(rows),29)
        self.assertEqual(sum(r['offset']==0 for r in rows.values()),11)
        self.assertEqual({dt for dt,r in rows.items() if r['name']=='甲申' and r.get('sinceNewYear',-1)>=0},
                         {'1987-02-04','2090-02-03'})
        self.assertEqual(rows['2026-08-07']['dayBefore'],'壬子')
