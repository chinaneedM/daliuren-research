from pathlib import Path
import runpy
import unittest

G = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'daquan-charts-2852-r1.py'))


class DaquanPlates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = G['audit']()
        plates = G['read']('daquan-charts-2852-r1.json')['plates']
        cls.books = {b: G['expand'](b, plates[b]) for b in plates}

    def test_coverage(self):
        self.assertEqual(self.r['aligned'], {'000': 603, '010': 3, '002': 10, '011': 9})
        for b, n in zip('KTD', (700, 632, 710)):
            self.assertEqual(len(self.books[b]), 720)
            self.assertEqual(self.r['totals'][b]['sequence']['三支'], n)
            self.assertEqual(self.r['totals'][b]['title']['全格'], 156)
            self.assertEqual(self.books[b]['乙卯6'][0], '午丑申')
            self.assertEqual(self.books[b]['乙酉6'][0], '亥午丑')

    def test_ambiguity(self):
        self.assertEqual(self.books['K']['甲子5'][0], '□□□')
        self.assertEqual(self.r['trial']['K']['甲子5'], '戌午寅')
        self.assertEqual(self.books['K']['丁丑10'][-1], '重題')
        self.assertEqual(self.books['T']['甲子8'][0], '□□□')
        self.assertEqual(self.r['trial']['T']['甲子8'], '子巳戌')
        self.assertEqual(self.books['D']['乙巳7'][-1], '重題')

    def test_literal(self):
        for b in 'KT':
            self.assertEqual(self.books[b]['辛亥8'][0], '卯辛丑')
            self.assertEqual(self.books[b]['辛酉8'][0], '未子巳')
        self.assertEqual(self.books['D']['辛亥8'][0], '卯申丑')
        self.assertEqual(G['kind']('卯辛丑'), '非支')
        self.assertEqual(G['kind']('午□辰'), '缺')
        self.assertEqual(self.books['T']['甲子6'][0], '寅酉申')

    def test_compare(self):
        r = self.r['comparisons']
        for pair, total, same in [('KT', 627, 614), ('KD', 694, 671), ('TD', 630, 617),
                                  ('KF', 695, 664), ('TF', 628, 610), ('DF', 701, 688)]:
            self.assertEqual((r[pair]['covered'], r[pair]['same']), (total, same))
        self.assertEqual(len(r['KD']['initial']), 4)
        self.assertEqual(G['locate']('T', '乙亥'), [13, '左', '右下'])
        self.assertEqual(G['locate']('D', '辛卯'), [23, '', '左下二'])
