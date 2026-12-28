"""Recheck the 82 retained multi-branch cases against fixed observations."""
import json
from collections import Counter
from pathlib import Path
import runpy
import unittest

STUDY = Path(__file__).resolve().parents[1] / 'study'
Q = runpy.run_path(str(STUDY / 'research/facsimile-choices-2838-r1.py'))


class ShehaiThreeScans(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = Q['read']('shehai-three-scans-82-2838-r1.json')
        cls.rows = cls.data['rows']
        cls.index = {r['key']: r for r in cls.rows}

    def test_census_and_scores(self):
        scores = Q['audit']()
        self.assertEqual(len(self.index), 82)
        self.assertEqual(scores['NCL']['parity_first'], dict(unique=77, tied=3, excluded=2))
        self.assertEqual(scores['NCL']['depth_after_parity'], dict(unique=45, tied=15, excluded=22))
        self.assertEqual(scores['NCL']['class_projection'], {'见机': 53, '察微': 24, '季': 2, '复等': 3})
        self.assertEqual(scores['M']['rank_depth_membership'],
                         {'both': 59, 'rank_only': 12, 'depth_only': 11})

    def test_read_before_inference(self):
        self.assertEqual(len({r['location']['417'][0] for r in self.rows}), 81)
        self.assertEqual([r['key'] for r in self.rows if '□' in r['417_before']],
                         ['庚寅11', '癸卯3', '甲辰3'])
        self.assertEqual([r['key'] for r in self.rows if '□' in r['417']], ['癸卯3'])
        self.assertEqual(self.index['癸卯3']['417'], '丑□酉')
        self.assertEqual(self.index['癸卯3']['weak_reading'], '丑亥酉')
        self.assertEqual(sum(r['417'] == r['NCL'] == r['UW'] for r in self.rows), 79)
        for r in self.rows:
            self.assertEqual(len({r[f][0] for f in ('417', 'NCL', 'UW')}), 1)
            if '□' not in r['417_before']:
                self.assertEqual(r['417_before'], r['417'])
            if '□' not in r['417']:
                self.assertEqual(r['417'], r['NCL'])

    def test_page_maps(self):
        structural = Q['read'](self.data['file_reference'])
        pages = [i for b in structural['ncl_structure']['units']
                 for i in range(b['first'][0], b['last'][0]+1) if i not in b['exclude_left']]
        for row in self.rows + self.data['neighbors']:
            k = row['key']
            index = 12 * Q['CYCLE'].index(k[:2]) + int(k[2:]) - 1
            record = row.get('location', row)
            self.assertEqual(record['417'], [65 + index // 2, '上下'[index % 2]])
            self.assertEqual(record['NCL'], pages[index])
            self.assertEqual(record['UW'], structural['uw_starts'][index // 120] + index % 120)

    def test_two_transpositions(self):
        failures = []
        for r in self.rows:
            for f in ('417', 'NCL', 'UW', 'M', 'G'):
                seq = r[f]
                if '□' in seq:
                    continue
                if any(Q['advance'](a, r['delta']) != b for a, b in zip(seq, seq[1:])):
                    failures.append((r['key'], f, seq))
        self.assertEqual(failures, [('癸未5', 'UW', '巳酉丑'), ('乙卯10', 'UW', '酉卯子')])

    def test_manual_and_different_loci(self):
        self.assertEqual(Counter(r['manual']['mark'] for r in self.rows), {'明': 50, '同': 32})
        for r in self.rows:
            t = Q['STEMS'].index(r['key'][0])
            self.assertEqual(r['manual']['line'], r['lessons'][0][0])
            self.assertEqual(r['manual']['column'], r['key'][1])
            self.assertEqual(r['manual']['pages'], [540 + t, 534 + t])
        self.assertEqual(self.index['甲辰5']['manual']['line'], '戌')
        self.assertEqual(self.index['甲辰5']['M'], '子申辰')
        self.assertEqual(sum(r['M'] == r['G'] for r in self.rows), 70)
        self.assertEqual(sum(r['M'] == r['NCL'] for r in self.rows), 70)
        self.assertEqual(sum(r['M'] == r['NCL'] == r['G'] for r in self.rows), 68)
        self.assertEqual([r['key'] for r in self.rows if r['G'] != r['NCL']],
                         ['戊辰7', '丁亥5', '辛卯3', '乙卯6'])
