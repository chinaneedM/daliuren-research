"""The commentary can preserve a different first branch or an entire sequence."""
import json
from pathlib import Path
import unittest

D = Path(__file__).resolve().parents[1] / 'study/data'


def read(name):
    return json.loads((D / name).read_text(encoding='utf-8'))


class OtherReadings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read('xiyi-other-readings-2841-r1.json')
        cls.rows = cls.data['rows']
        cls.base = {r['key']: r for r in read('shehai-three-scans-82-2838-r1.json')['rows']}
        cls.new = {r['key']: r for r in cls.rows}

    def test_sample_not_chosen_by_comment(self):
        split = read('manual-shehai-2840-r1.json')['replay']['discriminating']
        self.assertEqual([r['key'] for r in self.rows if r['subset'] == 'split'], [r['key'] for r in split])
        self.assertEqual([r['key'] for r in self.rows if r['subset'] == 'tie'],
                         [k for k, r in self.base.items() if len(r['depth_after_parity']) > 1])
        self.assertEqual(len(self.new), 38)
        for k, r in self.new.items():
            src = self.base[k]
            p = src['location']['NCL']
            self.assertEqual((r['NCL'], r['M'], r['ncl_read'], r['parallel_diagram']),
                             (src['NCL'], src['M'], [p, p+1], src['location']))

    def test_sequences_are_only_the_explicit_three(self):
        other = {r['key']: r['other_initial'] for r in self.rows if r['other_initial']}
        self.assertEqual(other, {'丁卯3': '亥', '辛卯3': '丑', '丙子6': '寅', '癸酉6': '亥',
                                 '庚寅5': '子', '甲辰5': '子', '丁亥5': '未'})
        seq = {r['key']: r['other_sequence'] for r in self.rows if r['other_sequence']}
        self.assertEqual(seq, {'丁卯3': '亥酉未', '辛卯3': '丑亥酉', '丙子6': '寅酉辰'})
        branches = '子丑寅卯辰巳午未申酉戌亥'
        for k, v in other.items():
            self.assertIn(v, self.base[k]['eligible'])
            self.assertNotEqual(v, self.base[k]['NCL'][0])
            if k in seq:
                self.assertEqual(seq[k], ''.join(branches[(branches.index(v) + i*self.base[k]['delta']) % 12]
                                                  for i in range(3)))
        diff = {k for k, r in self.base.items() if r['NCL'][0] != r['M'][0]}
        self.assertEqual(len(diff), 12)
        self.assertTrue(diff <= self.new.keys())
        self.assertEqual(sum(other.get(k) == self.base[k]['M'][0] for k in diff), 5)
        self.assertEqual(sum(seq.get(k) == self.base[k]['M'] for k in diff), 1)

    def test_counting_and_context(self):
        rows = [r for r in self.rows if r['numbers']]
        self.assertEqual(len(rows), 6)
        for r in rows:
            src = self.base[r['key']]
            self.assertEqual(src['depths'], r['from_seat'])
            self.assertEqual(r['minus_one'], {k: v-1 for k, v in src['depths'].items()})
            for k, trail in src['marks'].items():
                self.assertEqual(trail[0][0], src['ground'][k])
                self.assertEqual(r['omit_seat'][k], sum(len(t[2:]) for t in trail[1:]))
        self.assertEqual([sum(r['numbers'] == r[f] for r in rows)
                          for f in ('from_seat', 'minus_one', 'omit_seat')], [4, 1, 1])
        self.assertEqual(self.new['己卯9']['numbers'], {'亥': 1, '未': 2})
        self.assertTrue(self.new['丙子6']['text_says_equal_without_number'])
        self.assertEqual(self.data['variants']['癸酉6']['UW'], '見機非是')
        for k in ('庚午9', '庚戌9'):
            self.assertEqual(self.base[k]['ground'], {'辰': '子', '寅': '戌'})
            self.assertEqual(self.base[k]['depths'], {'辰': 2, '寅': 2})
