"""The number of harms and the initial transmission are different observables."""
from pathlib import Path
import runpy
import unittest

C = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study/research/counting-limits-2844-r1.py'))
D = C['read']('counting-limits-2844-r1.json')


class Limits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = C['audit']()
        cls.rows = {r['key']: r for r in cls.result['rows']}

    def test_replay(self):
        self.assertEqual(self.result, D['audit'])
        self.assertEqual(len(self.rows), 82)
        self.assertEqual(sum(len(r['parts']) for r in self.rows.values()), 169)
        self.assertEqual(sum(r['counts']['interior'] != r['counts']['minus_one'] for r in self.rows.values()), 64)
        for m, s in self.result['stats'].items():
            self.assertNotIn('reverse', s['shifts'])
            self.assertTrue(all(sum(values)==82 for values in s['vs_initials'].values()))
            self.assertTrue(all(r['resolved'][m][0] in r['top'][m] for r in self.rows.values()))

    def test_literal_examples(self):
        for e in D['examples']:
            counts = self.rows[e['key']]['counts']
            matches = [mode for mode in C['MODES'] if counts[mode] == e['numbers']]
            self.assertEqual(matches, e['matching_modes'])
        self.assertEqual(self.rows['甲辰5']['parts'], {'戌': ['寅甲','卯乙',''], '子':['辰','戊未己戌','']})
        self.assertEqual(self.rows['甲午11']['parts']['辰'], ['寅甲','卯','乙'])
        self.assertEqual(self.rows['庚子3']['parts']['午'], ['申庚','酉辛',''])
        self.assertEqual(self.rows['甲午11']['counts']['interior'], {'辰':1, '申':1})
        self.assertNotEqual(self.rows['甲午11']['counts']['home'], {'辰':1, '申':1})
        self.assertEqual((11-3) % 12, C['F']['analyze']('甲辰5')['delta'])  # 亥将卯时
        self.assertEqual(C['F']['analyze']('甲辰9')['layer'], '无')

    def test_distinguish_ties(self):
        s = self.result['stats']
        self.assertEqual(s['interior']['shifts'], {'same':71, 'become_tie':8, 'resolve':3})
        self.assertEqual(s['both']['shifts'], {'same':81, 'resolve':1})
        self.assertEqual(s['both']['changed_after_resolution'], [])
        self.assertEqual(s['interior']['changed_after_resolution'],
                         '丁卯9 己卯9 辛卯9 己亥9 甲辰8 乙卯9'.split())
        for k in s['interior']['changed_after_resolution']:
            r = self.rows[k]
            self.assertEqual(set(r['initials'].values()), {r['resolved']['interior'][0]})
        self.assertEqual(s['interior']['resolved_agreement'], {'G':62,'NCL':64,'M':74})
        self.assertEqual(s['seat']['resolved_agreement'], {'G':56,'NCL':58,'M':68})

    def test_surviving_counterexamples(self):
        notes = C['read']('xiyi-other-readings-2841-r1.json')['rows']
        for key in ('己卯9', '丁卯3', '戊辰6'):
            pair = next(x['numbers'] for x in notes if x['key']==key)
            self.assertEqual(pair in self.rows[key]['counts'].values(), key != '己卯9')
        self.assertEqual(self.rows['丁卯12']['counts']['interior'], {'申':0,'辰':0})
        self.assertEqual(self.rows['丁卯12']['top']['home'], '辰')

    def test_additional_diagram(self):
        figure = D['supplement']['甲辰8']
        self.assertEqual(figure['top'], '未子酉亥')
        self.assertEqual(figure['base'], '甲未辰酉')
        r = C['F']['analyze']('甲辰8')
        self.assertEqual([a+b for a,b in zip(figure['top'],figure['base'])],
                         r['lessons'][:3]+['亥酉'])
        self.assertEqual(r['lessons'][3], '寅酉')
        self.assertEqual(C['advance']('寅',r['delta']), '未')
        self.assertEqual(C['advance']('未',r['delta']), '子')
