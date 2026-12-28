import copy
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'tanyuan-full-table-2847-r1.py'))
D = R['Q']['read']('tanyuan-full-table-2847-r1.json')


class TanyuanFullTable(unittest.TestCase):
    def test_observations(self):
        short, fifth = R['combine'](D['rows'])
        self.assertEqual((len(short), len(fifth)), (720, 720))
        result = R['audit']()
        self.assertEqual(result['initial'], [])
        self.assertEqual(result['triple'], {'丁酉9': ['亥卯未', '亥卯午'],
                                             '甲辰10': ['申亥寅', '申辰寅']})
        self.assertEqual(result['label'], {'甲午11': ['涉害', '涉室'],
                                            '癸酉7': ['無依重審', '無依'],
                                            '庚寅12': ['始入', '□入']})

    def test_scope(self):
        out = R['audit']()
        self.assertEqual(out['covered'], {'one': 369, 'many': 179})
        self.assertEqual(out['sequence_exceptions']['short'], [])
        self.assertEqual(out['sequence_exceptions']['fifth'],
                         [['丁酉9', '亥卯未', '亥卯午'], ['甲辰10', '申亥寅', '申辰寅']])

    def test_occurrences(self):
        out = R['audit']()
        self.assertEqual(out['single_exceptions'], ['戊辰11'])
        self.assertEqual(out['repeated_upper'], {'重審': 14, '元首': 15, '無依重審': 4})
        self.assertEqual(out['single_replay'], {'始入': 104, '重審': 114, '元首': 119,
                                                '無依重審': 28, '無依始入': 2, '無依元首': 2})
        for key, expected in [('甲子5', '始入'), ('甲子11', '重審'), ('戊辰11', '始入')]:
            self.assertEqual(R['single'](R['Q']['analyze'](key)), expected)

    def test_wrong_location(self):
        altered = copy.deepcopy(D['rows'])
        altered[0][1][1] += 1
        with self.assertRaises(AssertionError):
            R['combine'](altered)
