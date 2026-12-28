from collections import Counter
from pathlib import Path
import runpy
import unittest

K = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'cuiyan-full-2851-r1.py'))


class CuiyanFull(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = K['audit']()

    def test_completeness(self):
        self.assertEqual(self.r['full']['counts'], dict(same=683, different=28, partial=9))
        self.assertEqual(self.r['additional']['counts'], dict(same=531, different=4, partial=6))
        self.assertEqual(len(self.r['position_inference']), 11)
        self.assertIn('丁亥9', self.r['additional']['partial'])

    def test_edits(self):
        changes = self.r['edited']
        self.assertEqual(Counter(v[-1] for v in changes.values()),
                         dict(old=24, new=1, partial=1))
        self.assertEqual(changes['乙卯6'], ['午丑申', '戌巳子', '午丑申', 'new'])
        self.assertEqual(changes['丁卯9'][0], '□亥卯')
        self.assertEqual(set(self.r['outside']), {'甲寅4', '己未9', '辛巳11', '辛卯11'})

    def test_eight(self):
        self.assertEqual(self.r['direction'], dict(forward=6, backward=10))
        rows = self.r['eight']
        self.assertEqual(rows['甲寅4'], ['亥丑丑', '丑亥亥', '申巳寅'])
        self.assertEqual(sum(x != y for x, y, z in rows.values()), 1)
        self.assertEqual(sum(x != z for x, y, z in rows.values()), 7)
        self.assertEqual(rows['己未11'], ['酉酉酉', '酉酉酉', '亥丑卯'])

    def test_title_does_not_overwrite(self):
        diffs = self.r['additional']['different']
        self.assertEqual(diffs['己未9'], ['未亥卯', '亥卯未'])
        self.assertEqual(diffs['辛卯11'], ['卯巳未', '巳未酉'])
        self.assertIn('辛丑11', self.r['additional']['partial'])
