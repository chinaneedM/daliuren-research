"""Civil chart integration across source precision, clock policies and boundaries."""
import unittest
from dataclasses import replace
from datetime import datetime, UTC, timedelta

from daliuren import CivilChartInput, build_civil_charts
from daliuren.civil_record import SCHEMA, term_table_fingerprint
from daliuren.chart_time import DayBoundary, HourSource
from daliuren.solar_months import MonthGeneralBoundary, SolarTermTable, bundled_solar_terms
from daliuren.chart_record import build_chart_record
from daliuren.year_life import YearPillar

INSTANT = MonthGeneralBoundary.TERM_INSTANT_CANDIDATE
MIDNIGHT = DayBoundary.MIDNIGHT


def entry(wall, zone="Asia/Shanghai", **kwargs):
    return CivilChartInput(datetime.fromisoformat(wall), zone, MIDNIGHT, **kwargs)


class CivilRecordTests(unittest.TestCase):
    def test_ordinary_complete_manual_equivalence(self):
        inp = entry("2026-03-20T09:00", current_year=YearPillar("丙","午"))
        batch = build_civil_charts(inp)
        self.assertEqual(batch.schema, SCHEMA)
        self.assertEqual(batch.selected.chart.inputs.month_branch, "卯")
        self.assertEqual(batch.selected.chart.inputs.month_general, "戌")
        self.assertEqual(batch.selected.chart.inputs.chosen_hour, "巳")
        self.assertEqual(batch.selected.chart.explicit_calendar_year_branch, "午")
        self.assertEqual(batch.selected.chart, build_chart_record(batch.selected.chart.inputs))
        self.assertIs(batch.scenario(batch.selected.key), batch.selected)
        self.assertEqual(len(batch.table_fingerprint), 64)

    def test_month_boundary_recalculates_month_markers(self):
        batch = build_civil_charts(entry("2026-02-04T04:02"))
        self.assertTrue(batch.is_ambiguous)
        self.assertIsNone(batch.selected)
        self.assertEqual([(s.month_term.branch,s.general_term.branch) for s in batch.scenarios],
                         [("丑","子"),("寅","子")])
        a,b = (s.chart for s in batch.scenarios)
        self.assertEqual(a.plate,b.plate)
        self.assertEqual(a.course,b.course)
        self.assertNotEqual(a.month_qi.life_qi.position,b.month_qi.life_qi.position)
        self.assertEqual((a.strength.primary.ruling_element,b.strength.primary.ruling_element),
                         ("water","wood"))
        self.assertIsNone(a.calendar.year)
        selected = build_civil_charts(replace(batch.inputs,supplied_month_branch="寅"))
        self.assertEqual(selected.solar_months,batch.solar_months)
        self.assertEqual(selected.selected.chart,b)
        with self.assertRaises(ValueError):
            build_civil_charts(replace(batch.inputs,supplied_month_branch="卯"))

    def test_general_boundary_rebuilds_independent_plates(self):
        batch = build_civil_charts(entry("2026-03-20T22:46",month_general_boundary=INSTANT))
        self.assertIsNone(batch.selected)
        self.assertEqual([(s.month_term.branch,s.general_term.branch) for s in batch.scenarios],
                         [("卯","亥"),("卯","戌")])
        a,b = (s.chart for s in batch.scenarios)
        self.assertNotEqual(a.plate,b.plate)
        self.assertNotEqual(a.lessons,b.lessons)
        for row in batch.scenarios:
            r=row.chart
            for palace in r.palaces:
                self.assertEqual(palace.heaven_branch,r.plate.heaven_on(palace.earth_branch))
            self.assertEqual(r.marker("calendar.general").position.earth_palace,r.inputs.chosen_hour)
        one = build_civil_charts(replace(batch.inputs,supplied_month_general="戌"))
        self.assertEqual(one.selected.chart,b)
        self.assertEqual(one.solar_months,batch.solar_months)
        with self.assertRaises(ValueError):
            build_civil_charts(replace(batch.inputs,supplied_month_general="子"))

    def test_day_vs_instant_and_timezone(self):
        sh = entry("2026-02-18T22:30")
        jp = entry("2026-02-18T23:30","Asia/Tokyo")
        a,b = (build_civil_charts(x) for x in (sh,jp))
        self.assertEqual(a.clock.utc_time,b.clock.utc_time)
        self.assertEqual((a.selected.general_term.branch,b.selected.general_term.branch),("亥","子"))
        c = build_civil_charts(replace(sh,month_general_boundary=INSTANT))
        self.assertEqual(c.selected.general_term.branch,"子")
        self.assertEqual(a.selected.month_term,b.selected.month_term)

    def test_zi_start_and_active_number_independent(self):
        inp = entry("2026-02-18T23:30")
        a=build_civil_charts(inp)
        b=build_civil_charts(replace(inp,day_boundary=DayBoundary.ZI_START_23,active_hour=7))
        self.assertEqual(a.clock.utc_time,b.clock.utc_time)
        self.assertNotEqual(a.clock.pillar_date,b.clock.pillar_date)
        self.assertEqual(a.solar_months,b.solar_months)
        self.assertEqual(b.clock.hour_source,HourSource.ACTIVE_NUMBER)
        self.assertEqual(b.clock.active_number,7)
        self.assertEqual((b.clock.clock_hour_branch,b.selected.chart.inputs.chosen_hour),("子","午"))
        self.assertEqual((a.selected.chart.generals.day_night,b.selected.chart.generals.day_night),
                         ("NIGHT","DAY"))

    def test_repeated_time_and_invalid_gap(self):
        inp=entry("2024-11-03T01:30","America/New_York")
        with self.assertRaisesRegex(ValueError,"Ambiguous"):
            build_civil_charts(inp)
        a=build_civil_charts(replace(inp,fold=0))
        b=build_civil_charts(replace(inp,fold=1))
        self.assertEqual(b.clock.utc_time-a.clock.utc_time,timedelta(hours=1))
        self.assertEqual((a.clock.local_time.fold,b.clock.local_time.fold),(0,1))
        with self.assertRaisesRegex(ValueError,"gap"):
            build_civil_charts(entry("2024-03-10T02:30","America/New_York"))

    def test_custom_table_and_coverage(self):
        source=bundled_solar_terms()
        shifted=tuple(replace(t,utc_time=datetime(2026,2,18,16,0,tzinfo=UTC))
                      if t.name=="雨水" and t.utc_time.year==2026 else t for t in source.terms)
        table=SolarTermTable("TEST_ONLY_MIDNIGHT",source.time_tolerance,shifted)
        batch=build_civil_charts(entry("2026-02-18T12:00"),table=table)
        self.assertIs(batch.table,table)
        self.assertEqual(batch.solar_months.term_source,table.source)
        self.assertIsNone(batch.selected)
        self.assertEqual(tuple(s.general_term.branch for s in batch.scenarios),("子","亥"))
        self.assertNotEqual(batch.table_fingerprint,term_table_fingerprint(source))
        self.assertNotEqual(batch.table_fingerprint,term_table_fingerprint(
            replace(table,time_tolerance=timedelta(0))))
        with self.assertRaisesRegex(ValueError,"bracketing"):
            build_civil_charts(entry("2003-11-19T12:00"))

    def test_all_2026_term_boundaries(self):
        table=bundled_solar_terms()
        n=0
        for term in table.terms:
            if term.utc_time.year != 2026:
                continue
            inp=entry(term.utc_time.replace(tzinfo=None).isoformat(),"UTC",
                      month_general_boundary=INSTANT)
            batch=build_civil_charts(inp,table=table)
            self.assertEqual(len(batch.scenarios),2)
            self.assertIsNone(batch.selected)
            self.assertEqual(batch.scenarios[-1].month_term.term if term.longitude%30 else
                             batch.scenarios[-1].general_term.term,term)
            for s in batch.scenarios:
                self.assertEqual(s.chart.inputs.month_branch,s.month_term.branch)
                self.assertEqual(s.chart.inputs.month_general,s.general_term.branch)
            n+=1
        self.assertEqual(n,24)
