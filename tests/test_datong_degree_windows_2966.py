from pathlib import Path
import runpy
import unittest

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/datong-degree-windows-2966-r1.py'))
A=R['A']
F=R['F']


class InverseLabels(unittest.TestCase):
    def test_masks(self):
        for y,obs in R['OBS'].items():
            values=A['annual'](y)
            for p,row in obs.items():
                lo,hi=R['observation'](y,p)
                self.assertTrue(lo<=values[p]<hi)
                self.assertEqual(hi-lo,F(1,24 if len(row[-1])==2 else 100))
        self.assertEqual([p for p,(_,_,t) in R['OBS'][1524].items() if len(t)==2],list('亥辰寅'))

    def test_inverse_projection(self):
        for p,(_,b) in A['LIMITS'].items():
            lo,hi=R['window'](p)
            self.assertTrue(lo<=b<hi)
            self.assertLess(hi-lo,F(1,20))
        a,b=R['invert'](1524,'申')
        c,d=R['invert'](1599,'申')
        self.assertTrue(a<c<b<d)
        self.assertEqual(R['window']('申'),(c,b))
        self.assertEqual((round(float(c),6),round(float(b),6)),(6.877463,6.884382))

    def test_three_integer_readings(self):
        for key,expected in [('分野',(1,12,6,2)),('歌',(1,4,10,2)),('过宫',(0,8,2,1))]:
            rows=R['shifts'](key)
            actual=(sum(a<=0<b for a,b in rows),sum(a<1 and 0<b for a,b in rows),
                    sum(a<F(1,2) and -F(1,2)<b for a,b in rows),R['maximum_overlap'](key))
            self.assertEqual(actual,expected)
            # Independent sweep. Interval ends precede new starts at a shared point.
            events=sorted(event for a,b in rows for event in [(a,1),(b,-1)])
            n=peak=0
            for x,change in events:
                n+=change
                peak=max(peak,n)
            self.assertEqual(peak,expected[-1])

    def test_does_not_invert_a_generated_time(self):
        # The forward method should be unnecessary. The numeric threshold is held out.
        before=R['window']('申')
        old=A['LIMITS']['申']
        try:
            A['LIMITS']['申']=('毕',None)
            self.assertEqual(R['window']('申'),before)
        finally:
            A['LIMITS']['申']=old
