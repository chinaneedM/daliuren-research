import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["yiyou-combines-3359","pohua-example-3360","pohua-clock-3361","pohua-title-3362"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Pohua(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_pairs(self):
        self.assertEqual((len(self.x['rows']),len(self.x['exact'])),(30,10))
        self.assertEqual(set(self.x['joint']),{'乙巳5','乙酉9'})
        self.assertEqual(self.x['nets'],['乙酉9'])
        self.assertEqual(self.x['rows']['乙酉9']['matches'],sorted(['申巳','辰酉','子丑']))

    def test_tiger(self):
        a,b,c=[self.y['rows'][k] for k in ('甲戌5','壬戌2','癸巳4')]
        self.assertEqual((a['branchPlaces'],a['triplePlaces']),([2,3],[2]))
        self.assertTrue(b['upperDeath'] and b['lowerQi'] and not b['lowerDeath'])
        self.assertEqual((c['literal'],c['relation'],c['upperQi']),('克','同',False))

    def test_dual_hours(self):
        self.assertEqual(set(self.z['allThree']['A']),set('酉戌亥子丑寅D'))
        self.assertFalse(self.z['allThree']['B'] or self.z['allThree']['C'])
        self.assertEqual([len(v['卯']['hits']) for v in self.z['results'].values()],[1,2,2])
        self.assertEqual({v['general'] for v in self.z['rows'].values()},set('亥戌午'))

    def test_titles(self):
        self.assertEqual(self.w['dayTotals']['Aboth'],[36,2])
        for k,ms in [('庚午11',[3,4]),('己卯5',[]),('壬辰2',[5,6])]:
            a,b=[self.w['rows'][k]['models'][i]['cases'] for i in ('A0','A1')]
            self.assertEqual(sorted(c['m'] for c in a+b if c['both']),ms)
            if k=='己卯5':
                self.assertFalse(any(c['upper'] for c in a+b))
            if k=='壬辰2':
                self.assertTrue(any(c['m']==8 and c['generals']=='白常玄' and not c['upper'] for c in a))
