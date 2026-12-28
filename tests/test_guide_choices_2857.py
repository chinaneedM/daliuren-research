from pathlib import Path
import runpy
import unittest

P = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'guide-choices-2857-r1.py'))


class GuideChoices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = P['audit']()

    def test_scope(self):
        rows = self.r['rows']
        self.assertEqual(len(P['index']()), 125)
        self.assertEqual(len(rows), 14)
        self.assertEqual(self.r['multiple_by_position'], {'贼': 24, '克': 15})
        self.assertEqual(sum('涉害' in r['labels'] for r in rows.values()), 8)
        self.assertEqual([k for k, r in rows.items() if '重審' in r['labels']], ['癸卯3'])
        self.assertEqual(self.r['distinct'], ['辛卯9', '癸卯3', '癸酉6', '己亥9'])
        for k in self.r['distinct']:
            self.assertEqual(rows[k]['triple'][0], rows[k]['rank'])

    def test_crosswalk(self):
        rows = self.r['rows']
        self.assertTrue(all(r['triple'] == r['charts']['D'] for r in rows.values()))
        self.assertEqual(self.r['contrasts']['T'], [12, []])
        self.assertEqual(self.r['contrasts']['xiyi'], [14, ['戊辰7']])
        self.assertEqual(self.r['contrasts']['manual'], [14, ['癸酉6']])
        self.assertEqual(len(self.r['contrasts']['yuan'][1]), 5)
        self.assertEqual(rows['甲申3']['charts']['K'], '午寅辰')
        self.assertEqual(rows['甲申3']['triple'], '午辰寅')

    def test_first_only(self):
        e = self.r['early']
        self.assertEqual(len(e), 15)
        self.assertEqual(len(self.r['losses']), 8)
        self.assertEqual(e['辛酉12'][1:], ['亥', '', '亥'])
        self.assertEqual(e['乙酉6'][1:], ['午亥', '午', '亥'])
        self.assertEqual(self.r['affected_narratives'],
                         ['G1925-V4-OFF-25', 'G1925-V4-D16-C09', 'G1925-V4-D19-C04'])

    def test_layers(self):
        r = self.r['rows']['癸卯3']
        self.assertEqual(r['lessons'], ['亥癸', '酉亥', '丑卯', '亥丑'])
        self.assertEqual((r['direction'], r['positions'], r['eligible']), ('贼', '34', '丑亥'))
        self.assertEqual((r['rank'], r['depth'], r['triple']), ('丑', '亥', '丑亥酉'))
        self.assertEqual(P['first_only'](r['lessons']), '丑')

    def test_index_checkout(self):
        raw = (P['study'] / 'GUIDE-1925-VOL4-COMPLETE-CASE-INDEX-R1.json').read_bytes()
        lf = raw.replace(b'\r\n', b'\n')
        self.assertEqual(P['decode_index'](lf.replace(b'\n', b'\r\n')), P['decode_index'](lf))
        with self.assertRaises(AssertionError):
            P['decode_index'](lf + b' ')
