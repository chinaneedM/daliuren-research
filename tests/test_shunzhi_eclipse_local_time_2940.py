from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/shunzhi-eclipse-local-time-2940-r1.py"))
class ShunzhiEclipseLocalTime2940(unittest.TestCase):
    def test_source_label_replay(self):
        self.assertEqual(M["verify"](),dict(groups=13,strict_groups=11,span_minutes=108,changed_branch_groups=2,night_date_control=True))
    def test_zi_and_yin_boundaries(self):
        f=M["equal_minute"]
        self.assertEqual(f("子","初",0,0),1380)
        self.assertEqual(f("子","正",0,0),0)
        self.assertEqual(f("丑","正",3,1),166)
        self.assertEqual(f("寅","初",0,10),190)
    def test_uncertain_glyphs_and_night_not_silently_normalized(self):
        d=M["read"]("shunzhi-eclipse-local-time-2940-r1.json")
        self.assertEqual([r["place"] for r in d["records"] if r["status"]!="READABLE"],["江西","门川"])
        self.assertEqual(d["date_control"]["reported_ganzhi"],"戊戌")
        self.assertEqual(d["date_control"]["next_ganzhi"],"己亥")
