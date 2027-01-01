import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["interval-light-3226","pure-positions-3227","dark-generals-3228","ten-mixed-3229"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class PureAndMixed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_polarity(self):
        self.assertEqual(self.x['exact'],['卯辰巳','寅卯辰巳'])
        self.assertEqual(min(self.x['six'].values()),4)
        self.assertEqual([len(v['bad']) for v in self.x['models'].values()],[8,4,17])
        self.assertEqual(len(self.x['without_unseen']),4)

    def test_slots(self):
        for t in self.y['books'].values():
            self.assertEqual(len(t),14)
            self.assertEqual(sorted(v['unique'] for v in t.values() if v['allYin'] and v['initialIn']),
                             [3,3,4,4,5,5,5,5,5])
        a=self.y['relaxed']
        self.assertEqual(len(a),13)
        self.assertEqual(sum(v['inLessons'] for v in a),3)
        self.assertEqual([v['key'] for v in a if v['test'][0] in v['pool']],['己亥11'])
        self.assertFalse(any(v['test']==v['chosen'] for v in a))

    def test_jimao(self):
        a=self.z['rows']
        self.assertEqual([sum(v[p] for v in a) for p in ['triplet','quartet','passes']],[1,2,0])
        self.assertEqual([v['phase'] for v in a if v['triplet']],[['夜']])
        for t in self.z['matches'].values():
            self.assertEqual([v['key'] for v in t],['己卯11'])
        self.assertEqual(self.z['companion'],['六','后'])

    def test_carriers(self):
        self.assertEqual(sum(map(len,self.w['maps'].values())),10)
        self.assertEqual(self.w['maps']['申'],['生土','生水'])
        for t in self.w['books'].values():
            a=t['keys']
            self.assertEqual(sum(len(a[x]) for x in ('全缺初','四仲','四孟','四季')),720)
            self.assertEqual(a['戌加未'],['壬辰10'])
            self.assertEqual(t['colour'],'午卯子')
        a=self.w['books']['S']['keys']
        self.assertEqual(len(set(a['本墓'])^set(a['火土同墓'])),14)
        self.assertEqual(len(set(a['本生'])^set(a['火土同生'])),25)
