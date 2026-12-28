"""Reproduce the list comparison without treating any listed key as a known answer."""
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study/research/bifa-93-2842-r1.py'))


class BifaList(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = R['read']('bifa-93-2842-r1.json')
        cls.result = R['audit']()

    def test_literal_scope(self):
        self.assertEqual([r['key'] for r in self.result['focus']],
                         '甲辰5 甲戌11 戊辰7 戊戌7 丙子6 戊辰6 戊子4 庚辰6 丁亥5 壬戌8 甲申11 庚子3 乙卯9 乙卯3 庚寅3 甲申5'.split())
        explicit = [(x['day'], x['preferred_initial'], x['preferred_sequence'])
                    for x in self.doc['terms'] if x['role'] == 'explicit']
        self.assertEqual(explicit, [('甲辰', '子', '子申辰'), ('甲戌', '子', None)])
        self.assertTrue(all(x['role'] == 'listed' and x['preferred_initial'] is None
                            and x['preferred_sequence'] is None for x in self.doc['terms'][2:]))
        self.assertEqual(set(self.doc['pages']), set(self.doc['scans']))
        for k, v in self.doc['scans'].items():
            self.assertLessEqual(max(self.doc['pages'][k]), v['pages'])
            self.assertEqual(len(v['sha256']), 64)

    def test_numerical_partition(self):
        rows, groups = R['predict']()
        self.assertEqual(len(rows), 82)
        self.assertEqual(self.result['partition'], dict(none=44, tied=3, support=20, other=13, same=2))
        self.assertEqual(sum(bool(x['same']) for x in rows), 23)
        self.assertTrue(all(len(r['support']) <= 1 for r in rows))
        self.assertEqual({r['key'] for r in rows if r['same'] and r['support']},
                         {'甲辰8', '己酉8', '癸未9', '癸卯9'})
        self.assertEqual(groups['rank'], groups['rank_exclude_same_pool'])
        self.assertEqual(len(set(groups['rank'])), 16)
        self.assertEqual(len(self.result['controls']), 22)

    def test_alternate_filters_and_observations(self):
        c = self.result['comparisons']
        self.assertEqual(c['rank'], dict(n=16, shared=16, extra=[], missed=[]))
        self.assertEqual(c['rank_without_same_adjustment']['extra'], ['甲辰8', '己酉8'])
        self.assertEqual(set(c['rank_no_ties']['missed']), {'戊辰6', '戊辰7', '戊戌7'})
        self.assertEqual(c['rank_expand_to_same']['n'], 24)
        self.assertEqual((c['depth']['n'], c['depth']['shared']), (21, 12))
        self.assertEqual(self.result['support_in_16']['NCL'], ['戊戌7', '丁亥5'])
        self.assertEqual(self.result['support_in_16']['G'], ['戊辰7', '戊戌7'])
        self.assertEqual(len(self.result['support_in_16']['M']), 5)
