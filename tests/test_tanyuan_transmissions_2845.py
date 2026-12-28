import copy
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'tanyuan-transmissions-2845-r1.py'))
D = R['Q']['read']('tanyuan-transmissions-2845-r1.json')
Z = {x['key']: x for x in D['cells']}


class TanyuanTransmissions(unittest.TestCase):
    def test_table(self):
        result = R['audit']()
        self.assertEqual(result['by_step'], {'比定': 97, '深': 67, '孟': 9, '仲': 3, '日上': 3})
        self.assertEqual((result['non_successive'], result['different_prediction']), ([], []))
        self.assertEqual(result['by_label']['涉害'], {'深': 38, '仲': 1})
        self.assertEqual(Z['丁卯12']['label'], '涉害')
        self.assertEqual(Z['甲午11']['label'], '涉室')

    def test_locations(self):
        q = R['Q']
        loc = [R['locator'](r['key'], r['lessons'][0][0]) for r in q['all_choices']()]
        expected = [[p, col, row] for p, size in enumerate([8] + [12]*3 + [11]*12 + [4], 60)
                    for col in range(1, size+1) for row in range(1, 5)]
        self.assertEqual(sorted(loc), expected)
        self.assertEqual(Z['乙酉6']['cell'], [65, 11, 4])
        self.assertEqual(Z['丙申6']['seq'], '戌巳子')

    def test_edits(self):
        out = R['audit']()
        self.assertEqual((out['column_checks'], out['expanded_checks']), (40, 52))
        self.assertEqual(out['outside_errata'], ['乙酉6'])
        self.assertEqual(out['before_outside_rank'], ['乙卯6'])
        self.assertEqual(out['note_disagrees'], ['己丑5', '己酉5', '乙卯6'])
        self.assertEqual([Z[k]['seq'] for k in out['note_disagrees']], ['卯亥未', '卯亥未', '午丑申'])

    def test_controls(self):
        diff = {k: set(v) for k, v in R['audit']()['different_initial'].items()}
        self.assertEqual({s: len(v) for s, v in diff.items()}, {'E': 27, 'M': 15, 'NCL': 24})
        edited = {v['key'] for v in D['edits']}
        self.assertEqual(edited - diff['NCL'], {'乙卯6', '辛卯3', '戊辰7'})
        self.assertEqual(diff['NCL'] - edited, {'丁亥5'})
        self.assertEqual(diff['M'] - edited, {'丙申6'})

    def test_misread_count(self):
        wrong = copy.deepcopy(D['edits'])
        wrong[0]['counts']['戌'] = 2
        with self.assertRaises(AssertionError):
            R['evaluate'](D['cells'], wrong)
