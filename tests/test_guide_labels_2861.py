from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'guide-labels-2861-r1.py'))


class GuideHeadings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = R['audit']()

    def test_denominators(self):
        self.assertEqual(self.r['counts'], {
            '无直接贼克': [31, 28, 0, 0, 0, 0, 0, 31], '单贼': [35, 31, 0, 34, 0, 0, 0, 1],
            '比后取一': [22, 16, 0, 1, 1, 8, 6, 7], '单克': [20, 16, 18, 0, 0, 0, 0, 2],
            '比后仍多': [14, 14, 0, 1, 0, 0, 8, 5], '多位同神': [3, 3, 1, 0, 0, 0, 0, 2]})
        self.assertEqual(sum(x[1] for x in self.r['counts'].values()), 108)

    def test_equal_counts_different_sets(self):
        images = self.r['readings']
        text = {k for k, v in images.items() if '涉害' in v[-1]}
        geometry = {k for k, v in images.items() if v[1] == '比后仍多'}
        self.assertEqual((len(text), len(geometry), len(text & geometry)), (14, 14, 8))
        self.assertEqual({images[k][0] for k in text-geometry}, {'乙酉8', '丙寅6', '丙午8'})
        prior = R['Q']['read']('guide-choices-2857-r1.json')['result']['rows']
        self.assertEqual(geometry, {v['id'] for v in prior.values()})

    def test_recurrences(self):
        self.assertEqual(len(self.r['repeats']), 13)
        self.assertEqual(sum(map(len, self.r['repeats'].values())), 30)
        self.assertEqual(self.r['changed_tags'], ['甲戌12', '乙酉8', '丙寅6', '癸亥10'])
        self.assertEqual(self.r['changed_print'], ['辛巳5', '丙寅6'])
        self.assertEqual(self.r['readings']['G1925-V4-OFF-17'][-1], ['知一', '涉害'])

    def test_prior_and_print(self):
        self.assertEqual(self.r['differences'], {
            'G1925-V4-OFF-07': ['子寅戌', '午寅戌'], 'G1925-V4-OFF-17': ['午未寅', '子未寅'],
            'G1925-V4-D16-C08': ['亥申寅', '申亥寅'], 'G1925-V4-D16-C13': ['丑戌寅', '午戌寅']})
