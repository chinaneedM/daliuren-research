import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["secondary-colours-3256","carried-elements-3257","seasonal-shares-3258","mother-recovery-3259"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class SecondaryColours(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_colours(self):
        a=self.x['rows']
        self.assertFalse(any(v['colour']==v['sameAnchor'] for v in a.values()))
        self.assertEqual([x for x,v in a.items() if v['colour']==v['samePair']],['木','火'])
        self.assertEqual(sorted(self.x['rotations'].values()),[0,0,0,1,2])

    def test_held(self):
        self.assertTrue(all(v['innerControl'] and v['outerControl'] and v['shared'] for v in self.y['rows'].values()))
        self.assertEqual(len(self.y['compatible']),5)
        self.assertEqual([v['fits'] for v in self.y['compatible'] if v['mapping']['乙']=='金'],[5])
        self.assertEqual(''.join(sorted(''.join(v['signs'] for v in self.y['rows'].values()))),
                         ''.join(sorted(Y['Z'])))

    def test_year(self):
        self.assertEqual([sum(v) for v in self.z['ideal'].values()],[72]*5)
        self.assertEqual(self.z['possibleFinalMonths'],86493225)
        self.assertEqual(self.z['comparison']['365']['earthPerSeason'],'73/4')
        self.assertEqual(self.z['comparison']['354']['excess'],-6)

    def test_rescue(self):
        self.assertEqual(self.w['controls'],{'0':64,'1':25,'2':30,'5':1})
        self.assertTrue(all(v['canBlock'] and not v['childEqualsHeld'] for v in self.w['rows'].values()))
        self.assertEqual(len(self.w['exact']),1)
        self.assertEqual(self.w['cyclic'],[[n,n//2] for n in range(3,14,2)])
