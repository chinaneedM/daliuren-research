from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/bazhuan-guanyue-2915-r1.py"))
class BazhuanGuanyue2915(unittest.TestCase):
    def test_source_controls(self):
        self.assertEqual(M["verify"]()["cases"],6)
    def test_trial_seat_adds_one_day_without_removing_gui(self):
        seats="寅辰巳未巳未申戌亥丑"
        self.assertEqual(M["same_seat_days"](seats[:7]+"丑"+seats[8:])-M["same_seat_days"](seats),{"辛丑"})
    def test_xin_chou_distinct_edge_control(self):
        self.assertEqual(M["geometry"]("辛丑","亥","申","戌"),("丑辰辰未",3))
        self.assertEqual(M["geometry"]("辛丑","亥","申","丑"),("辰未辰未",2))
    def test_jicheng_hour_not_silently_replaced(self):
        self.assertEqual(M["geometry"]("己未","酉","亥","未")[0],"巳卯巳卯")
        self.assertEqual(M["geometry"]("己未","酉","未","未")[0],"酉亥酉亥")
