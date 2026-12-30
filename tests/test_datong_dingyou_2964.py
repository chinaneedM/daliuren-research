from datetime import date
from fractions import Fraction as F
from pathlib import Path
import runpy
import unittest

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/datong-dingyou-2964-r1.py'))
label,passage,regular,interval=[R[k] for k in ('label','passage','regular','interval')]


class DatongHeldOut(unittest.TestCase):
    def test_grid(self):
        self.assertEqual(label(date(2000,1,7).toordinal())[1],'甲子')
        self.assertEqual(R['SUMMER']+R['WINTER'],R['YEAR']/2)
        self.assertEqual((R['winter'](1384)-R['BASE']+55)%60,F('55.0375'))
        for y in (1594,1597,1599):
            self.assertEqual((R['winter'](y)-R['BASE']+55)%60,
                             (F('55.0375')+(y-1384)*R['YEAR'])%60)
            for i in (0,2):
                _,points=R['segment'](y,i)
                self.assertTrue(all(a<b for a,b in zip(points,points[1:])))
        with self.assertRaises(ValueError):
            R['longitude'](1384)
        with self.assertRaises(ValueError):
            R['curve'](5,1)

    def test_hundred_ke_short_final(self):
        d=date(1597,2,25).toordinal()
        widths=[]
        for i in range(24):
            for j in range(5):
                t=d+F(i,24)+F(j,100)
                lo,hi=interval(t)
                self.assertEqual(t,lo)
                self.assertEqual(hi-lo,F(1,600 if j==4 else 100))
                self.assertEqual(label(hi-F(1,86400)),label(t))
                self.assertNotEqual(label(hi),label(t))
                widths.append(hi-lo)
        self.assertEqual(sum(widths),1)

    def test_earlier_controls(self):
        self.assertEqual(label(passage(1594,'亥')),('1594-02-25','乙酉','未正初'))
        self.assertEqual(label(passage(1599,'亥')),('1599-02-25','辛亥','戌正三'))
        self.assertEqual(label(passage(1599,'未')),('1599-07-01','丁巳','酉正二'))
        self.assertEqual(label(regular(1599,'未')),('1599-06-22','戊申','戌初初'))
        self.assertEqual(label(regular(1594,'亥'))[1],'庚辰')
        self.assertLess(abs(R['longitude'](1599)-F('4.816204')),F(1,10**6))
        self.assertLess(abs(R['segment'](1599,0)[1][65]-F('71.851091')),F(1,10**6))

    def test_printed_cases(self):
        self.assertEqual(label(passage(1597,'亥')),('1597-02-25','辛丑','辰正二'))
        self.assertEqual(label(passage(1597,'未')),('1597-07-01','丁未','卯正一'))
        self.assertEqual(label(regular(1597,'亥')),('1597-02-20','丙申','未初二'))
        self.assertEqual(label(regular(1597,'未')),('1597-06-22','戊戌','辰初一'))
        for p,d in zip('亥未',(5,9)):
            t,u=passage(1597,p),regular(1597,p)
            self.assertEqual(int(t)-int(u),d)
            self.assertTrue(u<int(t)-1<t)
            # Intra-day test. Old label prior to the quarter containing the transition.
            self.assertNotEqual(label(t),label(interval(t)[0]-F(1,86400)))

    def test_margin_and_independent_interval_bounds(self):
        for p in '亥未':
            t,u=passage(1597,p),passage(1599,p)
            a,b=interval(t)
            c,d=interval(u)
            self.assertEqual((c-b-730,d-a-730),(F(50,100),F(52,100)))
            self.assertTrue(c-b < u-t < d-a)
            self.assertTrue(2*R['YEAR'] < c-b < 2*R['SKY'] < d-a)
        v=passage(1597,'未')
        self.assertEqual(int((v-interval(v)[0])*86400),57)
        self.assertEqual(label(v-F(1,1440))[2],'卯正初')

    def test_discretization_is_not_unique(self):
        for y in (1597,1599):
            for p in '亥未':
                t=passage(y,p)
                other=R['alternative_rate'](y,p)
                self.assertNotEqual(t,other)
                self.assertEqual(label(t),label(other))
                self.assertEqual(int((t*24%1)*4),int((t*24%1)*100/24))
        # A point halfway between two competing first-ke boundaries.
        t=date(1597,7,1).toordinal()+F(6,24)+F(882,86400)
        self.assertEqual(label(t)[2],'卯正一')
        self.assertEqual(int((t*24%1)*4),0)
