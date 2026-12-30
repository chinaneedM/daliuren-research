import runpy
import unittest
from pathlib import Path

Q=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/early-qing-terms-2958-r1.py'))
P=Q['printed']
R=Q['residuals']
B=Q['branch']


class EarlyQingTerms(unittest.TestCase):
    def test_two_new_readings_propagate(self):
        for term,capital,sheng in [('冬至',291,321),('大寒',836,866)]:
            row=P('康熙十五',term)
            self.assertEqual((row['顺天府'],row['盛京']),(capital,sheng))
            for place,t in Q['A']['minutes']('kangxi',term).items():
                self.assertEqual(row[place],t)
            self.assertEqual((sheng-15)-capital-Q['mei']()['盛京'],-15)

    def test_direct_versus_anchor_free(self):
        for year in ('顺治十五','康熙十五','康熙十八'):
            for term in Q['TERMS']:
                row=P(year,term)
                self.assertEqual(list(Q['offsets'](row,'顺天府').values()),[40,30,12,8,5,-10])
                for place in row:
                    self.assertEqual(list(R(year,term,place).values()),[0]*6)
                self.assertEqual(sum(Q['offsets'](row,'山东').values()),50)

    def test_no_imputation(self):
        year='康熙十一'
        for term,count in [('冬至',3),('大寒',4)]:
            with self.assertRaises(ValueError):
                R(year,term,'顺天府')
            self.assertEqual(list(R(year,term).values()),[0]*count)
        self.assertIsNone(P(year,'冬至')['浙江福建'])
        self.assertIsNone(P(year,'冬至',blank_zero=True)['顺天府'])
        self.assertEqual(P(year,'冬至',blank_zero=True)['浙江福建'],345)

    def test_boundary_and_failed_alternative(self):
        row=P('康熙十八','冬至')
        self.assertEqual([row[p] for p in ['顺天府','朝鲜','盛京','江西']],[1339,1379,1369,1329])
        for place in ('盛京','朝鲜'):
            self.assertEqual(B(row[place]),'亥')
            self.assertEqual(B(row['顺天府']+15+Q['mei']()[place]),'子')
        self.assertEqual(B(row['朝鲜']+1),'子')
        self.assertEqual(B(P('顺治十五','大寒')['江西']),'寅')

    def test_mei_full_vector(self):
        self.assertEqual(list(Q['mei']().values()),[40,30,12,8,5,-10,-15,-20,-34,-38,-52,-68])
