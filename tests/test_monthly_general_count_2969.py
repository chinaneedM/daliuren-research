import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/monthly-general-count-2969-r1.py'))


class CountAudit(unittest.TestCase):
    def test_endpoints(self):
        for reverse,source in ((False,'SHISI'),(True,'TAIBAI')):
            for m,actual in enumerate(M[source]):
                self.assertEqual(M['endpoint'](m,reverse),actual)
                self.assertNotEqual(M['endpoint'](m,reverse,False),actual)
        self.assertEqual([m+1 for m in range(12) if M['SHISI'][m]!=M['TAIBAI'][m]],[1,3,9,11])
        self.assertEqual([m+1 for m in range(12) if M['P'][m]!=M['X_HOUR'][m]],[9])
        self.assertEqual([h for h in M['T_HOUR'] if h not in M['Z']],['甲'])

    def test_printed_examples(self):
        expected={1775:(15,'癸亥',20,'戊辰'),1810:(8,'癸亥',13,'戊辰'),1889:(5,'辛亥',10,'丙辰')}
        for y,values in expected.items():
            d,day,base,final,middle,mid_day=M['EXAMPLES'][y]
            self.assertEqual(M['add'](day,middle-d),mid_day)
            self.assertEqual((base,final),(values[0],values[2]))
            for row in M['replays'](y):
                self.assertEqual(row[:4],values)
                self.assertGreater(row[4],0)
                self.assertEqual(row[3][1],M['endpoint'](0))
                self.assertNotEqual(M['add'](day,5),row[3])
                self.assertEqual(M['add'](day,6)==row[3],y==1889)

    def test_relative_to_rain_water(self):
        self.assertEqual([[r[5] for r in M['replays'](y)] for y in M['EXAMPLES']],
                         [[1158,1154],[-3872,-3879],[-12773,-12771]])
        self.assertEqual(M['clock'](5,2,6),336)
        with self.assertRaises(ValueError):
            M['clock'](1,4,0)

    def test_repeated_endpoint(self):
        self.assertEqual([n for n in range(1,16) if M['add']('癸丑',n).endswith('辰')],[3,15])
        self.assertEqual([n for n in range(1,16) if M['add']('庚戌',n).endswith('亥')],[1,13])

    def test_yiwei_sequence(self):
        dates=M['YIWEI']
        ds=[M['distance'](a,b) for a,b in zip(dates,dates[1:])]
        self.assertTrue(set(ds)<={14,15,16})
        # 11th month contains day 30, preceded by leap 10.
        self.assertEqual(sum(ds),sum([30,29,30,29,30,29,30,30,29,30,29])+30-5)
        a,b=[list(M['year_rows'](i)) for i in [False,True]]
        self.assertEqual([r[0] for r,s in zip(a,b) if r!=s],[4,12])
        for rows in [a,b]:
            for r in rows:
                self.assertEqual(r[7][1],M['SHISI'][r[0]-1])
                self.assertEqual(r[5][1],r[8])
                self.assertLess(r[4],r[3])
            self.assertEqual([r[0] for r in rows if r[-1]>0],[3,7])
        self.assertEqual([r[0] for r in a if r[-1]==0],[1,4,9])
        self.assertEqual([r[0] for r in b if r[-1]==0],[1,9])
        self.assertEqual((a[3][7],b[3][7]),('己亥','丁亥'))
        self.assertEqual((a[-1][7],b[-1][7]),('庚子','戊子'))
