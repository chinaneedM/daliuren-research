import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["endpoint-examples-3314","endpoint-distance-3315","endpoint-portal-3316","endpoint-titles-3317"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Terminal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_plates(self):
        self.assertEqual(self.x['辛未5']['mounts']['A'][0],'六白后')
        self.assertEqual(self.x['戊戌11']['mounts']['A'][0],'后蛇六')
        self.assertFalse(self.x['戊戌11']['door'])
        self.assertTrue(self.x['辛未5']['door'])

    def test_transfer_steps(self):
        self.assertEqual(self.y['rotations'],{'2':['后蛇六'],'4':['六白后'],'8':['后白六'],'10':['六蛇后']})
        self.assertEqual({k for k,r in self.y['rows'].items() for v in r.values() if not v['regular']},
                         {'辛丑10夜'})
        for v in self.y['stats'].values():
            self.assertEqual(v['狡童']+v['泆女'],v['regular']+1)
            self.assertEqual(v['portal'],6)

    def test_overlap(self):
        for n,v in self.z['stats'].items():
            self.assertEqual([v[f] for f in ('firstPair','fourFirst','fourPair','gatePair')],[6,9,0,2])
            self.assertEqual({k for k,r in self.z['rows'].items() if n in r and
                              r[n]['gate'] and r[n]['endpoint']},{'辛未5昼','辛巳9昼'})

    def test_labels(self):
        self.assertEqual(len(self.w['pool']),60)
        self.assertEqual(set(self.w['supplement']),{'乙巳9','乙丑9','己未5'})
        self.assertEqual(self.w['stats']['S'],dict(keys=55,same=35,reverse=5,double=1,absent=14))
        for n,c in self.w['stats'].items():
            self.assertEqual(c['keys'],sum(c.get(f,0) for f in ('same','reverse','double','absent')))
            self.assertEqual(c['keys'],self.y['stats'][n]['regular']+1)
        for k in self.w['supplement']:
            self.assertEqual(self.w['rows'][k]['tables']['S']['g'][0],'六后白')
