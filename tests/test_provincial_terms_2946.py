from pathlib import Path
from fractions import Fraction
import runpy
import unittest

A = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                      'study/research/provincial-terms-2946-r1.py'))
D = A['D']
delta = A['deltas']
clock = A['clock']


class ProvincialTerms(unittest.TestCase):
    def test_units(self):
        self.assertEqual(D['clock'],{'ke_per_half':4, 'fen_per_ke':15})
        self.assertEqual(clock(('子','初',0,0)), -60)
        self.assertEqual(clock(('寅','正',3,14))+1,clock(('卯','初',0,0)))
        for row in [('寅','正',4,0),('子','初',0,15),('丑','初',False,0),('己','初',2,0)]:
            with self.assertRaises(ValueError):
                clock(row)

    def test_kangxi(self):
        expected = {'顺天府':0,'盛京':30,'浙江福建':12,'江南':8,'山东':5}
        for term in ('冬至','大寒'):
            self.assertEqual(delta('kangxi',term,'顺天府'),expected)
        self.assertEqual(list(A['minutes']('kangxi','冬至').values()), [291,321,303,299,296])
        self.assertEqual(list(A['minutes']('kangxi','大寒').values()), [836,866,848,844,841])
        self.assertEqual(''.join(r[0] for r in D['kangxi']['冬至']),'寅卯卯寅寅')

    def test_qianlong_blank_and_province_split(self):
        spring = delta('qianlong','立春','浙江')
        rain = delta('qianlong','雨水','浙江')
        self.assertEqual(spring, {'盛京':14,'三姓':38,'浙江':0,'福建':-3,'山东':-12})
        self.assertEqual(rain, {**spring, '江南':-6})
        self.assertEqual(delta('qianlong','立春','浙江',blank_zero=True),rain)
        with self.assertRaises(ValueError):
            delta('qianlong','立春','江南')
        self.assertNotIn('浙江福建', D['qianlong']['columns'])

    def test_arc_time_identity_and_reading_variants(self):
        table=D['wyg_790_626']
        self.assertEqual(len(table),16)
        for direction,d,m,s,mm,ss in table.values():
            exact, printed=A['converted']([direction,d,m,s,mm,ss])
            # Cross multiplication against half a printed second, without rounding.
            self.assertLess(abs(2*(d*3600+m*60+s)-30*(mm*60+ss)),15)
            self.assertEqual(round(exact),printed)
        for row,diff in [(['东',2,59,0,12,56],60),(['西',7,34,40,30,15],4)]:
            exact,printed=A['converted'](row)
            self.assertEqual(printed-round(exact),diff)

    def test_shared_clock_and_residuals(self):
        for term in ('立春','雨水'):
            r=A['residuals'](term)
            self.assertEqual(r['山东'],Fraction(-1872,5))
            self.assertTrue(all(abs(v)<60 for k,v in r.items() if k!='山东'))
            # Even a looser allowance of 60 seconds per entry cannot account for this.
            self.assertGreater(abs(r['山东']),120)
            rows=A['minutes']('qianlong',term)
            for shared in (-900,0,573):
                self.assertEqual((60*rows['浙江']+shared)-(60*rows['山东']+shared),720)
