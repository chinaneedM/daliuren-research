from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'cuiyan-counts-2849-r1.py'))


class CuiyanCounts(unittest.TestCase):
    def test_counts(self):
        result = R['audit']()
        self.assertEqual(result['totals'], {'重審': 254, '元首': 127, '比用': 97,
                                            '涉害': 82, '無直接': 160})
        self.assertEqual(result['by_direction'], {'贼': 68, '克': 29})

    def test_different_pairs(self):
        r = R['audit']()
        self.assertEqual((r['subsets'], r['first_subsets']), (2278, 28))
        self.assertEqual(r['double_of_three'], ['壬辰6', '丁未8'])
        self.assertEqual(r['unfiltered_ties'], ['戊子7', '戊午7'])
        self.assertFalse(set(r['none']) & set(r['unfiltered_ties']))

    def test_filter(self):
        q = R['Q']['analyze']
        self.assertEqual(q('戊辰7')['eligible'], '亥巳')
        self.assertEqual(q('戊子7')['eligible'], '午')
        self.assertEqual(q('乙卯6')['eligible'], '午戌')
        self.assertEqual(q('乙酉6')['eligible'], '亥')
        self.assertEqual(len(R['audit']()['none']), 7)
