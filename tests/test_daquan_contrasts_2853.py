from pathlib import Path
import runpy
import unittest

J = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'daquan-contrasts-2853-r1.py'))


class DaquanContrasts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = J['audit']()
        cls.rows = cls.r['rows']

    def test_separable(self):
        self.assertEqual(len(self.rows), 82)
        self.assertEqual(self.r['totals'], {'同定': 44, '深平': 15, '取序': 17, '取深': 6})
        for k in self.r['tests']:
            v = self.rows[k]
            self.assertEqual(len({s[0] for s in v['charts'].values()}), 1)
            self.assertNotEqual(v['charts']['T'][0], '□')
        self.assertEqual({k for k, v in self.r['tests'].items() if v == '取深'},
                         {'丁卯3', '乙卯3', '辛卯3', '己卯3', '甲辰5', '甲申5'})

    def test_subgroups(self):
        self.assertEqual(self.r['pools'], 41)
        self.assertEqual(set(self.r['split']), {'丑亥', '子戌'})
        for k in self.r['split']['子戌']:
            v = self.rows[k]
            self.assertEqual(v['counts'], dict(子=5, 戌=4))
            self.assertEqual(v['ground'], dict(子='辰', 戌='寅'))
            self.assertEqual(v['charts']['D'], '子申辰' if k[0] == '甲' else '戌午寅')
        self.assertEqual(J['Q']['analyze']('庚寅11')['lessons'][2], '辰寅')

    def test_neighbours(self):
        for stem, a in self.r['anchors'].items():
            self.assertEqual(a['丑'][:2], ['亥', '亥'])
            self.assertEqual(a['巳'][:2], ['丑', '丑'])
            self.assertEqual(a['卯'][:3], ['丑亥', '丑亥', '丑亥酉'])
            self.assertEqual(a['卯'][3:], ['丑亥酉' if stem == '癸' else '亥酉未']*3)
            v = self.rows[stem+'卯3']
            self.assertEqual(v['counts'], dict(丑=2, 亥=6))
            self.assertEqual(v['lessons'][2:], ['丑卯', '亥丑'])
        self.assertEqual(self.r['anchors']['己']['巳'][4], '□□□')

    def test_initial_only(self):
        for b, gaps, errors in [('K', 0, 6), ('T', 6, 2), ('D', 0, 0)]:
            t = self.r['reading'][b]
            self.assertEqual((len(t['unknown']), len(t['exceptions'])), (gaps, errors))
        for k in ['戊辰7', '戊戌7']:
            self.assertEqual(set(self.rows[k]['charts'].values()), {'巳亥巳'})
            self.assertEqual(self.rows[k]['outcome'], '深平')
        for b, n in [('F', 74), ('jingwei', 75), ('xiyi', 75), ('manual', 77), ('yuan', 63)]:
            self.assertEqual(sum(v[b][0] == v['charts']['D'][0] for v in self.rows.values()), n)
