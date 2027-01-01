import runpy
import unittest
from pathlib import Path
from fractions import Fraction as F

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/dingyou-clock-3061-r1.py'))
series=R['D']['annual'](1597)


class DingyouClock(unittest.TestCase):
    def test_edges_and_hour_reset(self):
        for m,e in enumerate(R['EDGES']):
            for j,b in enumerate(e[1:]):
                for offset,k in ((-1,j),(0,(j+1)%(len(e)-1))):
                    self.assertEqual(R['classify'](F(b*2+offset,172800))[0][m],k)
        self.assertEqual(R['classify'](series['午'])[0],(4,4,3))
        self.assertEqual(R['classify'](series['戌'])[0],(3,3,2))
        self.assertEqual(len(R['minimal_pairs']()),16)

    def test_transfer(self):
        data=list(R['windows']())
        self.assertEqual([(x[0],x[1]) for x in data],[(12,12),(3,8),(12,12)])
        self.assertEqual([p for p,(a,c) in R['calibrated']() if a.isdisjoint(c)],['午'])
        self.assertEqual([p for p,(a,c) in R['calibrated'](1597) if a.isdisjoint(c)],[])
        self.assertEqual(data[0][2:3]+data[0][4:5],('1597未','1524卯'))

    def test_vectors(self):
        groups=list(map(R['vectors'],range(3)))
        self.assertEqual(list(map(len,groups)),[7,9,7])
        self.assertEqual([len(groups[i].keys() & groups[j].keys()) for i,j in [(0,1),(0,2),(1,2)]],[0,3,0])
        # Direct control at an interior point. No enumeration of breakpoints.
        for p,t in series.items():
            x=t+F(81,86400)
            k=R['classify'](x)[0]
            self.assertEqual(k[0],k[2])
            self.assertEqual(int(x*24)-int(t*24),int(p=='午'))
            if p in '亥未':
                self.assertEqual(k[0],{'亥':2,'未':1}[p])
