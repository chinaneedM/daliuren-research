from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'guimao-calendar-2859-r1.py'))
v = R['comparison']()


class SunYangCalendars(unittest.TestCase):
    def test_month_and_bounds(self):
        self.assertEqual(R['Q']['read']('guimao-calendar-2859-r1.json')['result'], v)
        self.assertEqual((v['lunar_day'], v['civil']), (20, '1650-03-21'))
        self.assertEqual(v['reference'], '1650-03-20T19:43')
        with self.assertRaises(ValueError):
            R['day_in_month']('甲申', '甲寅', 30)

    def test_initial_can_mask_wrong_general(self):
        a, b = (v['tables'][s] for s in ('時憲術', '大統術'))
        self.assertEqual([a['offset'], b['offset']], [1, -1])
        self.assertEqual([a['general'], b['general']], ['戌', '亥'])
        self.assertEqual([a['raw'], b['raw']], ['丑亥', '丑'])
        self.assertEqual([a['triple'], b['triple']], ['丑亥酉', '丑子亥'])
        self.assertTrue(all(x != y for x, y in zip(a['lessons'], b['lessons'])))
        self.assertEqual(a['lessons'], R['P']['cases']()[0]['lessons'])

    def test_three_conventions(self):
        w = v['windows']
        self.assertEqual(w['子正换日时干连续'], ['壬寅壬子', '癸卯壬子', '癸卯甲子', '甲辰甲子'])
        self.assertEqual([[i for i, s in enumerate(vals) if s == '癸卯壬子']
                          for vals in w.values()], [[0, 1], [1], [1, 2]])
