import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['transmission-ends-3176','twin-plates-3177','six-edges-3178','mirror-union-3179']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class TransmissionEnds(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_route(self):
        labels=['支','干','支干']
        self.assertEqual([list(self.x['possible'].values()).count(s) for s in labels],[40,40,20])
        common=[]
        for s in labels:
            pool=[{k for k,v in t.items() if v['route']==s} for t in self.x['books'].values()]
            common.append(len(set.intersection(*pool)))
        self.assertEqual(common,[9,7,3])
        for t in self.x['books'].values():
            self.assertEqual({k for k,v in t.items() if v['cross']},{'己巳12'})
            for k,v in t.items():
                if v['normal']:
                    self.assertIn(v['route'],v['expected'])
                self.assertEqual(v['route']=='支干',v['home']==k[1])

    def test_triads(self):
        for t in self.y['gui'].values():
            self.assertEqual(t['癸酉5'],'巳丑酉')
            self.assertNotIn('巳酉丑',t.values())
        self.assertEqual(self.y['fits']['巳酉丑']['k'],'癸酉9')
        for k,seq in [('丁亥3','酉未巳'),('丁亥11','酉亥丑')]:
            for v in self.y['cases'][k]['words'].values():
                self.assertEqual((v['word'],v['generals'][1]),(seq,'贵阴常'))

    def test_meet(self):
        f=lambda a,b:{k for k,v in self.z.items() if v[a] and v[b]}
        a=f('lower','first')|f('lower','second')
        b,c=f('upper','first'),f('upper','second')
        self.assertEqual([len(a),len(b),len(c)],[10,9,5])
        self.assertFalse(a&(b|c))
        self.assertFalse(b&c)
        self.assertEqual(sum(v['own'] and v['dist']!=0 for v in self.z.values()),5)
        self.assertEqual(sum(v['cross'] and v['dist']!=0 for v in self.z.values()),55)

    def test_mirrors(self):
        for low in (1,7):
            for top in (1,7):
                t={k:v for k,v in self.w.items() if v['lower']==low and v['upper']==top}
                self.assertEqual(len(t),10)
                for k,v in t.items():
                    j=int(k[2:])
                    self.assertEqual(v['diagonal'],(low+1-j)%12)
                    if low==top:
                        self.assertEqual(v['diagonal'],low if j==1 else 8-low)
                    else:
                        self.assertIn(j,[4,10])
        self.assertEqual({k for k,v in self.w.items() if v['upper']==1 and v['lower']==7
                          and v['void']['mask']=='11'},{'乙卯4','辛酉10'})
