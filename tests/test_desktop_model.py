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

    def test_year_inputs_and_conflicts(self):
        r = manual_record("丁","亥","戌","巳", year="午", natal="子",
                          current_year="丙午", birth_year="甲子", elapsed_years="42",
                          annual_direction="MALE_FORWARD")
        self.assertEqual(r.year_life.distance.nominal_age, 43)
        self.assertEqual(r.year_life.birth_year.stem, "甲")
        self.assertTrue(all(x.direction.value == "MALE_FORWARD" for x in r.year_life.annual_candidates))
        for kwargs in (dict(birth_year="甲丑"), dict(elapsed_years="-1"),
                       dict(current_year="丙午", birth_year="甲子", elapsed_years="41"),
                       dict(elapsed_mod_12="12")):
            with self.assertRaises(ValueError):
                manual_record("丁","亥","戌","巳", **kwargs)

    def test_no_implicit_midnight_or_zero_active(self):
        for wall, active in [("2026-03-20",""), ("2026-03-20 22:46","0")]:
            with self.assertRaises(ValueError):
                civil_record(wall,"Asia/Shanghai","MIDNIGHT","TERM_INSTANT_CANDIDATE", active=active)
        r = civil_record("2026-03-20 22:46","Asia/Shanghai","MIDNIGHT",
                         "TERM_INSTANT_CANDIDATE", active="1", supplied_month_general="戌")
        self.assertEqual(r.clock.active_number, 1)
        self.assertEqual(len(r.scenarios), 1)
        self.assertEqual(r.selected.chart.inputs.month_general, "戌")

    def test_compact_palace_preserves_terms(self):
        from daliuren.desktop_model import palace_cell_text
        r = manual_record("丁","亥","戌","巳")
        for p in r.palaces:
            text = palace_cell_text(p)
            self.assertEqual(len(text.splitlines()), 5)
            self.assertIn("地盘" + p.earth_branch, text)
            self.assertIn("天盘" + p.heaven_branch, text)
            self.assertIn("五子元遁" + p.dungan.wuzi_yuandun_stem, text)
            self.assertIn(p.general.display_name, text)

    def test_custom_table_and_research_comparison(self):
        from daliuren.solar_months import bundled_solar_terms, SolarTermTable
        from daliuren.solar_table_file import loads_table, dumps_table
        from daliuren.desktop_model import compare_text, frozen_case_report, case_report_text
        original = bundled_solar_terms()
        table = SolarTermTable("TEST_SOURCE_NOT_HISTORICAL", original.time_tolerance, original.terms)
        self.assertEqual(loads_table(dumps_table(table)), table)
        r = civil_record("2026-03-20 22:46","Asia/Shanghai","MIDNIGHT","TERM_INSTANT_CANDIDATE",table=table)
        self.assertEqual(r.table, table)
        self.assertEqual(loads_chart(dumps_chart(r)), r)
        self.assertIn("差异：0 项", compare_text(r, r))
        self.assertIn("/inputs", compare_text(manual_record("丁","亥","戌","巳"),
                                              manual_record("丁","亥","戌","午")))
        with self.assertRaises(ValueError):
            compare_text(r, manual_record("丁","亥","戌","巳"))
        report = frozen_case_report("JINZHEN-C1-XINSI")
        self.assertEqual(len(report.charts), 2)
        text = case_report_text(report)
        self.assertIn("diagram_offset", text)
        self.assertIn("header", text)

    def test_invalid_table(self):
        import json
        from daliuren.solar_months import bundled_solar_terms
        from daliuren.solar_table_file import loads_table, dumps_table
        base = dumps_table(bundled_solar_terms())
        for key, value in (("source", ""), ("tolerance_seconds", True), ("terms", [])):
            bad = json.loads(base)
            bad[key] = value
            with self.assertRaises(ValueError):
                loads_table(json.dumps(bad))
        bad = json.loads(base)
        bad["terms"][1]["longitude"] = bad["terms"][0]["longitude"]
        with self.assertRaises(ValueError):
            loads_table(json.dumps(bad))
        with self.assertRaises(ValueError):
            loads_table(base.replace('"source":', '"source":"duplicate","source":', 1))
