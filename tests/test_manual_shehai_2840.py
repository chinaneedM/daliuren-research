"""Classify discriminating cases before comparing any of the initial transmissions."""
from collections import Counter
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study/research/manual-shehai-2840-r1.py'))


class ManualShehai(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = R['C']['load_cases']()
        cls.index = {r['key']: r for r in cls.rows}
        cls.result = R['audit']()

    def test_original_examples_and_two_reasons(self):
        cases = R['read']('manual-shehai-2840-r1.json')['examples']
        self.assertEqual((len(cases), len({x['key'] for x in cases})), (9, 8))
        self.assertEqual(cases[0]['printed_count'], '2/6；末句1/6')
        self.assertEqual(cases[0]['recount'], {'丑': 2, '亥': 6})
        self.assertEqual(cases[7]['path'], {'卯': ['戌=辛'], '巳': ['子=子', '丑=癸']})
        self.assertEqual(cases[7]['printed_count'], '称相等，未列数')
        self.assertEqual(cases[4]['path'], cases[-1]['path'])
        self.assertNotEqual(cases[4]['time'], cases[-1]['time'])

    def test_no_outcome_used_as_condition(self):
        fields = ('key', 'eligible', 'ground', 'depth_after_parity', 'lessons')
        for row in self.rows:
            result = R['choose']({name: row[name] for name in fields})
            self.assertEqual(result, R['choose'](row))
            self.assertIn(result[0], row['eligible'])
        self.assertEqual(self.result['stages'], {'比定': 97, '深': 67, '仲': 3, '日上': 3, '孟': 9})

    def test_discriminating_only(self):
        split = self.result['discriminating']
        self.assertEqual(len(split), 23)
        for src, n in [('M', 11), ('NCL', 1), ('E', 0)]:
            self.assertCountEqual([r[src] == r['depth'] for r in split], [True] * n + [False] * (23 - n))
            self.assertTrue(all(r[src] in (r['depth'], r['rank']) and r['rank'] != r['depth']
                                for r in split))
        self.assertEqual([x['key'] for x in split if x['NCL'] == x['depth']], ['辛卯3'])
        self.assertEqual(self.result['signature_count'], 41)
        self.assertEqual([len(self.result['split_groups'][s]) for s in ('M', 'NCL', 'E')], [3, 3, 0])
        self.assertEqual(len(self.result['manual_exceptions']), 15)

    def test_double_tie_by_scope(self):
        keys = [x['key'] for x in self.result['double_ties']]
        self.assertEqual(keys, ['戊辰6', '戊辰7', '戊戌7'])
        self.assertEqual([k for k in keys if self.index[k]['delta'] != 6], ['戊辰6'])
        for key in keys[1:]:
            r = self.index[key]
            self.assertEqual(r['depths'], {'亥': 4, '巳': 4})
            self.assertEqual(R['choose'](r), ('亥', '日上'))
            self.assertEqual(r['M'], '巳亥巳')
