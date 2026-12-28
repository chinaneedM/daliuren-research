from pathlib import Path
import runpy
import unittest

P = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'daquan-copies-2854-r1.py'))


class DaquanCopies(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = P['audit']()
        cls.a = P['expand'](cls.d['H'], 23)

    def test_identical_stream(self):
        self.assertEqual(sum(s['pages'] for s in self.d['scans'].values()), 455)
        self.assertEqual(self.d['matches'], {'h1-hb1': [[1, 1, [298705,
            'b9023fa6ffd31625eeafdb7fcb38330b03351e7339ec7ffc857a129202d7fe5e']]]})
        self.assertNotEqual(self.d['scans']['h1']['sha256'], self.d['scans']['hb1']['sha256'])

    def test_groups(self):
        r = self.d['result']
        self.assertEqual(set(r['groups']), {'丙戌', '壬戌', '癸午', '癸寅'})
        self.assertEqual(len(r['expanded']), 5)
        self.assertEqual(r['totals'], {'三支': 631, '缺': 80, '非支': 9})
        self.assertEqual(r['compare'], dict(covered=631, same=631, initial=[], variants={}))

    def test_read_as_written(self):
        self.assertEqual(self.a['丙寅8'][0], '□□□')
        self.assertEqual(self.a['辛亥8'][0], '卯辛丑')
        self.assertEqual(self.a['戊子5'][0], '巳丑□')
        self.assertEqual(self.a['癸卯8'][0], '午癸辰')
        for day in '丑卯巳未酉亥':
            self.assertEqual(self.a['癸'+day+'9'][0], '□□□')
        self.assertEqual(self.d['H']['癸寅'][0], [32, '', '左下'])
