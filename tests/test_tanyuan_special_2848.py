from pathlib import Path
import runpy
import unittest

H = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'tanyuan-special-2848-r1.py'))


class TanyuanSpecial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = H['audit']()
        cls.index = {k: (s, n) for k, c, s, n in cls.r['special']}

    def test_coverage(self):
        self.assertEqual(len(self.index), 172)
        self.assertEqual(sum(self.r['counts'].values()), 720)
        self.assertEqual(self.r['errors'], dict(short=[], fifth=[
            ['丁酉9', '亥卯未', '亥卯午'], ['甲辰10', '申亥寅', '申辰寅']]))
        self.assertEqual(sum(self.r['reverse_printed'].values()), 54)
        self.assertEqual([self.index[k][0] for k in self.r['no_kin']],
                         ['巳丑辰', '亥未丑', '亥未丑', '亥未辰', '巳丑丑', '巳丑丑'])

    def test_self_punishment(self):
        self.assertEqual(self.index['乙丑1'], ('辰丑戌', '杜傳始入'))
        self.assertEqual(self.index['壬辰1'], ('亥辰戌', '杜傳'))
        self.assertEqual(self.index['癸丑1'], ('丑戌未', '不虞元首'))
        self.assertEqual(self.r['labels']['杜傳'] + self.r['labels']['杜傳始入'], 21)
        for way, seq in [('summary', '卯午子'), ('chain', '卯子卯')]:
            self.assertEqual(self.r['alternatives'][way],
                             {g+'卯1': ['卯子午', seq] for g in '丁己辛'})

    def test_remote_choice(self):
        self.assertEqual(len(self.r['both_directions']), 22)
        self.assertEqual(len(self.r['multiple']), 11)
        self.assertIn(['壬辰10', '未戌', '巳', '戌'], self.r['multiple'])
        self.assertEqual(self.index['壬辰10'], ('戌丑辰', '嚆矢'))

    def test_precedence(self):
        alt = self.r['alternatives']
        self.assertEqual(len(alt['bypass']), 7)
        self.assertEqual(alt['bypass']['己未11'], ['酉酉酉', '亥丑卯'])
        self.assertEqual(len(alt['yin_partner']), 6)
        self.assertEqual(alt['yin_partner']['辛未4'], ['亥未未', '申未未'])
        self.assertEqual(len(set(alt['bypass']) & set(alt['yin_partner'])), 0)
