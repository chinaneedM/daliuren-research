from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'guide-variants-2862-r1.py'))
d = R['Q']['read']('guide-variants-2862-r1.json')
values = R['compare'](d['columns'])


class GuideColumns(unittest.TestCase):
    def test_support(self):
        self.assertEqual(values, d['results'])
        v = R['P']['audit']()
        self.assertEqual(set(values), set(v['differences']))
        for k, (orig, old) in v['differences'].items():
            self.assertEqual([values[k][x]['upper'] for x in ('from_print', 'inferred')], [orig, old])
        self.assertEqual([r['general'] for r in values.values()], list('亥戌酉子'))

    def test_substitution(self):
        first, second, _, _ = values.values()
        self.assertEqual(first['from_print']['generals'], '空勾常')
        self.assertEqual(first['inferred']['role'], '官財印')
        self.assertEqual(first['if_replayed'], ['亲1', '支1'])
        self.assertEqual(second['if_replayed'], ['支1'])
        self.assertEqual(second['from_print']['generals'], '虎常六')
        self.assertEqual(second['inferred']['hidden'], '甲辛丙')

    def test_transposition(self):
        v = values['G1925-V4-D16-C08']
        self.assertEqual(v['if_keep_branch'], ['亲1', '亲2', '将1', '将2'])
        self.assertEqual(v['if_replayed'], ['支1', '支2'])
        self.assertEqual(v['inferred']['hidden'], '戊辛□')

    def test_mao_star_is_not_a_chain(self):
        v = values['G1925-V4-D16-C13']
        self.assertEqual(v['if_keep_branch'], ['亲1'])
        self.assertEqual(v['if_replayed'], ['将1', '支1'])
        self.assertEqual(v['inferred'], dict(upper='午戌寅', generals='六后虎', role='兄子印', hidden='□丙庚'))
        self.assertNotEqual(R['a']('午', 3), '戌')
