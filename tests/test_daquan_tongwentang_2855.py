from pathlib import Path
from copy import deepcopy
import runpy
import unittest

P = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'daquan-tongwentang-2855-r1.py'))


class Tongwentang(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = P['audit']()
        cls.r = cls.d['result']
        cls.p = cls.r['probes']

    def test_scope(self):
        self.assertEqual(sum(len(g[1]) for g in self.d['HB'].values()), 412)
        self.assertEqual(self.r['totals'], {'三支': 644, '缺': 72, '非支': 4})
        self.assertEqual((self.r['all_read'], len(self.r['apart'])), (594, 24))
        self.assertEqual(self.r['missing'], ['癸未5', '癸亥5'])
        self.assertEqual(self.r['dissent'], [])
        for b, total, same in [('K', 639, 624), ('D', 638, 622), ('T', 602, 598), ('H', 601, 597)]:
            r = self.r['pairs'][b]
            self.assertEqual((r['covered'], r['same']), (total, same))

    def test_special(self):
        self.assertEqual(self.p['戊子5']['check'], ['虎視', '巳申丑'])
        self.assertEqual(self.p['戊子5']['readings']['H'], '巳丑□')
        self.assertEqual(self.p['戊子5']['readings']['HB'], '巳申丑')
        self.assertEqual(self.p['丁未7']['check'], ['無親八專', '巳丑丑'])
        self.assertEqual(self.p['丁未7']['readings']['T'], '巳丑巳')
        self.assertEqual(self.p['癸巳12']['check'], ['嚆矢', '未申酉'])

    def test_hypothesis(self):
        a = deepcopy(self.d['HB'])
        self.assertEqual(a['壬未'][1][0], '申辰子申辰')
        a['壬辰'][1][1] = '寅子巳戌'
        a['壬子'][1][-1] = '子寅卯辰'
        changed = P['charts'](a)['HB']
        original = P['charts'](self.d['HB'])['HB']
        delta = {k for k in changed if original[k] != changed[k]}
        self.assertEqual(delta, {'壬寅8', '壬申8', '壬午12', '壬子12'})
        for k in delta:
            self.assertEqual(self.p[k]['check'], ['单选', changed[k]])
            self.assertEqual(self.p[k]['readings']['D'], changed[k])

    def test_literal_groups(self):
        for day in '丑卯巳亥':
            r = self.p['辛'+day+'8']
            self.assertEqual(r['check'], ['单选', '卯申丑'])
            self.assertEqual(r['readings']['HB'], '卯辛丑')
        for day in '丑卯巳未酉亥':
            r = self.p['癸'+day+'9']
            self.assertEqual(r['readings']['HB'], '酉丑巳')
            self.assertEqual(r['check'], ['多选', None])

    def test_numeral_uncertainty(self):
        alt = deepcopy(self.d['HB'])
        for key, char in [('甲未', '五'), ('庚卯', '丑'), ('庚巳', '?')]:
            alt[key][1][0] = char + alt[key][1][0][1:]
        r = P['evaluate'](alt)
        self.assertEqual(r['totals']['三支'], 639)
        for k in ('all_read', 'apart', 'missing', 'dissent'):
            self.assertEqual(r[k], self.r[k])
