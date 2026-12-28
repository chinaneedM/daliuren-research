from pathlib import Path
import runpy
import unittest

D = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'daquan-biyong-2856-r1.py'))


class Biyong(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = D['audit']()['result']

    def test_four(self):
        self.assertEqual(list(self.r['four']), ['戊子4', '壬戌8', '庚子3', '乙卯3'])
        self.assertEqual([i for s, i in self.r['four'].values()], [5, 8, 10, 12])
        for k, (seq, i) in self.r['four'].items():
            row = self.r['rows'][k]
            self.assertEqual(self.r['focus'][1+i], k)
            self.assertEqual(row['support'], seq[0])
            self.assertEqual(seq == row['charts']['D'], i == 12)
        self.assertEqual(self.r['rows']['壬戌8']['raw'], '辰卯申')
        self.assertEqual(self.r['rows']['壬戌8']['left'], '辰申')

    def test_diagrams(self):
        self.assertEqual([x[1:] for x in self.r['diagrams']],
                         [['甲戌11', '辰午申', 0], ['庚辰6', '午丑申', 6], ['庚子3', '午辰寅', 10]])
        for _, key, triple, _ in self.r['diagrams']:
            self.assertEqual(self.r['rows'][key]['charts']['HB'], triple)
        self.assertEqual(self.r['conditional_only']['戊辰6'], '午丑申')
        self.assertNotEqual(self.r['rows']['戊辰6']['lessons'], self.r['rows']['庚辰6']['lessons'])
        self.assertEqual(self.r['conditional_only']['乙卯9'], '亥卯未')
        self.assertEqual(self.r['conditional_only']['甲戌11'], '子寅辰')

    def test_context(self):
        self.assertEqual(len(self.r['rows']), 38)
        self.assertEqual(self.r['chart_support'], ['甲辰5', '戊辰7', '戊戌7', '乙卯3', '甲申5'])
        self.assertEqual(self.r['outside_exception'], ['辛卯3'])
        for k in self.r['focus']:
            self.assertEqual(len({s[0] for s in self.r['rows'][k]['charts'].values()}), 1)
        self.assertEqual(self.r['rows']['辛卯3']['support'], '丑')
        self.assertEqual(self.r['rows']['辛卯3']['charts']['K'], '亥酉未')

    def test_guards(self):
        for day, seq in [('庚子', '戌午丑'), ('壬戌', '卯申丑'), ('乙卯', '亥亥亥'), ('戊子', '午子')]:
            with self.assertRaises(ValueError):
                D['invert'](day, seq)
        with self.assertRaises(ValueError):
            D['identify'](['卯戊', '戌卯', '亥辰', '午亥'])
