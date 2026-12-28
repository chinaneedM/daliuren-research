from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'tanyuan-editions-2846-r1.py'))


class TanyuanEditions(unittest.TestCase):
    def test_identity(self):
        result = R['audit']()
        self.assertEqual(result['sequences'], {})
        self.assertEqual(result['names'], {'甲午11': ['涉害', '涉室']})
        self.assertEqual(len(result['within']), 22)
        self.assertEqual(result['across'], ['甲午11', '癸亥5'])

    def test_typeset(self):
        q = R['Q']
        positions = [R['spread'](r['key']) for r in q['all_choices']()]
        self.assertEqual(len({tuple(p[0]) for p in positions}), 720)
        self.assertEqual(R['spread']('甲午11'), ([55, 11, 5], [56, 1]))
        self.assertEqual(R['spread']('癸亥5'), ([63, 11, 5], [64, 1]))
        self.assertEqual(R['spread']('丁卯12'), ([48, 11, 4], [48, 11]))

    def test_unbalanced(self):
        counter = R['audit']()['labels']
        self.assertEqual(counter['比用'], 52)
        self.assertEqual(counter['涉害'] + counter['改正涉害'], 64)
        self.assertEqual(counter['無依涉害'], 4)

    def test_variants(self):
        data = R['Q']['read']('tanyuan-editions-2846-r1.json')
        cols = data['errata_columns']
        self.assertEqual([v['column'] for v in cols], list(range(1, 21)))
        self.assertEqual([v['column'] for v in cols if v['seq'][0] != v['small_initial']], [7, 12])
        self.assertEqual(sum(len(v['counts']) for v in cols), 40)
