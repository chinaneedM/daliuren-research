"""The literal and conjectural readings must stay separate."""
from collections import Counter
from pathlib import Path
import runpy
import unittest

Q = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       'study/research/compare-transmissions-2839-r1.py'))


class ManualChoices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = Q['load_cases']()
        cls.index = {r['key']: r for r in cls.rows}

    def test_observations(self):
        result = Q['audit']()
        self.assertEqual(len(self.index), 179)
        single = [r for r in self.rows if len(r['eligible']) == 1]
        self.assertEqual(Counter(r['mark'] for r in single), {'明': 73, '同': 24})
        self.assertEqual(result['marks'], {'明': 123, '同': 56})
        self.assertEqual(result['same_first'], {'all': 163, 'EN': 11, 'NM': 3, 'EM': 2})
        self.assertEqual(Q['compare'](single)['same_first'], {'all': 95, 'EN': 1, 'NM': 1})
        self.assertEqual(result['same_M_NCL'], 166)
        self.assertEqual(result['same_three_scans'], 175)
        self.assertTrue(all(r['NCL'][0] == r['417'][0] == r['UW'][0] for r in self.rows))

    def test_order_with_strict_missing(self):
        result = Q['compare'](self.rows)
        self.assertEqual(result['non_successive'], {'417': ['丙子12'], 'UW': ['癸未5', '乙卯10'],
                                                     'NCL': [], 'M': ['丙申6']})
        self.assertEqual(result['partial'], {'417': ['癸卯3'], 'UW': [], 'NCL': [], 'M': []})
        self.assertEqual([r['key'] for r in self.rows if r['M'][0] not in r['raw']], ['丙申6'])
        self.assertEqual([r['key'] for r in self.rows if r['E'] not in r['eligible']], ['乙酉6'])

    def test_text_table_and_reordering(self):
        tests = Q['read']('manual-choices-179-2839-r1.json')['internal_checks']
        self.assertEqual([x['key'] for x in tests], ['甲午3', '丙申6'])
        for case in tests:
            row = self.index[case['key']]
            self.assertEqual((case['table'], case['table_pages']), (row['M'], row['pages']))
            seq = list(case.get('example', case['table']))
            i, j = [v - 1 for v in case['swap']]
            seq[i], seq[j] = seq[j], seq[i]
            self.assertEqual(''.join(seq), case['reading'])
            self.assertEqual(case['reading'], Q['step_sequence'](row, row['NCL'][0]))
        a, b = self.index['甲午3'], self.index['丙申6']
        self.assertEqual((a['mark'], a['M'], a['depths']), ('同', '戌申午', {'戌': 2, '寅': 6}))
        self.assertEqual((b['mark'], b['M'], b['raw'], b['eligible']), ('明', '巳戌子', '卯戌', '戌'))
        for col, seq in tests[1]['adjacent'].items():
            self.assertEqual(self.index['丙' + col + '6']['M'], seq)
