import runpy
import unittest
from pathlib import Path

P = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'guimao-texts-2858-r1.py'))
d = P['Q']['read']('guimao-texts-2858-r1.json')
a, b = P['cases']()


class GuimaoTests(unittest.TestCase):
    def test_witnesses(self):
        self.assertEqual([a, b], d['replay'])
        self.assertEqual([r['qualifier'] for r in d['witnesses']],
                         ['三貴空陷', '兩貴空陷', '兩貴空陷', '二貴空陷', '二貴皆空', '二貴空陷'])
        self.assertEqual([r['chart'] for r in d['witnesses']], ['丑亥酉']*5 + ['丑□酉'])
        self.assertEqual([r['report'] for r in d['witnesses']],
                         ['徹回', '撤回', '撤回', '果應', '果應', '果應'])

    def test_roles(self):
        self.assertEqual(a['lessons'], ['亥癸', '酉亥', '丑卯', '亥丑'])
        self.assertEqual((a['eligible'], a['rank'], a['below']), ('丑亥', '丑', '卯丑亥'))
        self.assertEqual(a['layouts'][a['mode']][:2], ['勾空朱勾', '朱勾空'])
        self.assertEqual(a['layouts']['昼'][1], '勾空常')
        self.assertEqual(a['hidden'], '辛己丁')

    def test_two_voids(self):
        self.assertEqual([a[k] for k in ('void', 'fallen', 'nobles', 'seats')], ['辰巳', '寅卯', '巳卯', '未巳'])
        self.assertFalse(set(a['triple']) & set(a['void'] + a['fallen']))
        self.assertEqual(set('巳酉丑') - set(a['triple']), {'巳'})
        self.assertEqual(a['layouts']['夜'][2][5], '阴')

    def test_other_traveller(self):
        self.assertEqual(b['triple'], '申酉戌')
        self.assertEqual([r['horse'] + r['horse_seat'] for r in (a, b)], ['巳未', '亥戌'])
        self.assertEqual([r['branch_month'] for r in (a, b)], [6, 9])
        self.assertEqual([r['wanderer'] for r in (a, b)], ['丑', '亥'])
        self.assertEqual(b['nobles'][0], b['horse'])
