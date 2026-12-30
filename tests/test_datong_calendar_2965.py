import runpy
import unittest
from pathlib import Path

A=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/datong-calendar-2965-r1.py'))
D=A['D']
label=A['label']


class AnnualPassages(unittest.TestCase):
    def test_sky_and_joint_dates(self):
        self.assertEqual(len(A['NAMES']),28)
        self.assertEqual(len(A['WIDTH']),28)
        self.assertEqual(sum(A['WIDTH']),D['SKY'])
        for y in (1597,1599):
            series=A['annual'](y)
            self.assertEqual(len(series),12)
            self.assertEqual(sorted(series.values()),list(series.values()))
            for p in '亥未':
                self.assertEqual(series[p],D['passage'](y,p))

    def test_old_controls(self):
        expected='辛亥戌正三 甲申巳正初 丁巳寅初一 戊子寅初二 丁巳酉正二 丁亥未初一 戊午亥正三 辛卯酉正三 癸亥午正一 壬辰未初一 己未未初二 丁亥寅初初'
        self.assertEqual([''.join(label(t)[1:]) for t in A['annual'](1599).values()],expected.split())
        self.assertEqual(label(A['annual'](1599)['子'])[0],'1600-01-27')

    def test_same_date_disagrees_on_hour(self):
        t=A['annual'](1599)['申']
        alt=A['annual'](1599,reverse=False)['申']
        self.assertEqual(label(t),('1599-06-02','戊子','寅初二'))
        self.assertEqual(label(alt),('1599-06-02','戊子','亥初三'))
        u=D['winter'](1599)+11*D['YEAR']/24
        self.assertEqual(label(u),('1599-06-07','癸巳','未初三'))
        self.assertEqual(int(u)-int(t),5)
        self.assertTrue(5 < u-t < D['F'](11,2))

    def test_replacement_hypotheses(self):
        for year,counts in [(1524,[8,7,4]),(1599,[7,9,3])]:
            base=A['annual'](year)
            for key,want in zip(('分野','歌','过宫'),counts):
                other=A['annual'](year,key)
                self.assertEqual(sum(int(t)==int(other[p]) for p,t in base.items()),want)
                self.assertFalse(any(label(t)==label(other[p]) for p,t in base.items()))
