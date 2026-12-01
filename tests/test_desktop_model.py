import unittest
from daliuren.desktop_model import manual_record, civil_record, scenario_views, palace_text
from daliuren.chart_file import dumps_chart, loads_chart


class DesktopModelTests(unittest.TestCase):
    def test_manual(self):
        record = manual_record("丁","亥","戌","巳")
        ((_, view),) = scenario_views(record)
        self.assertIs(view.record, record)
        self.assertEqual(tuple(x.number for x in view.lessons), (4,3,2,1))
        self.assertIn("地盘 巳  天盘 戌", palace_text(view.grid[0][0]))
        self.assertIsNone(record.inputs.month_branch)
        self.assertEqual(loads_chart(dumps_chart(record)), record)

    def test_civil_ambiguous(self):
        record = civil_record("2026-03-20 22:46","Asia/Shanghai",
                              "MIDNIGHT","TERM_INSTANT_CANDIDATE")
        self.assertIsNone(record.selected)
        self.assertEqual(len(scenario_views(record)), 2)
        self.assertEqual(tuple(k for k,_ in scenario_views(record)),
                         tuple(s.key for s in record.scenarios))

    def test_civil_explicit_input(self):
        for wall, zone, rule in [("2026-03-20 22:46+08:00","Asia/Shanghai","MIDNIGHT"),
                                 ("2026-03-20 22:46","","MIDNIGHT"),
                                 ("2026-03-20 22:46","Asia/Shanghai","")]:
            with self.assertRaises(ValueError):
                civil_record(wall, zone, rule, "TERM_INSTANT_CANDIDATE")

    def test_import_desktop(self):
        from daliuren.desktop import Desktop
        self.assertTrue(callable(Desktop))
