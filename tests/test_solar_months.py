"""Check official term timestamps, branch tables and boundary behavior."""

import unittest
from dataclasses import replace
from datetime import UTC, datetime, timedelta

from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import make_plate
from daliuren.solar_months import (
    NAOJ_SOURCE, MonthGeneralBoundary, SolarTerm, SolarTermTable, bundled_solar_terms,
    resolve_solar_months,
)

INSTANT = MonthGeneralBoundary.TERM_INSTANT_CANDIDATE


def chart_at(wall_time: str, zone: str = "Asia/Shanghai", *,
             boundary: DayBoundary = DayBoundary.MIDNIGHT, active_hour: int | None = None):
    return resolve_chart_time(datetime.fromisoformat(wall_time), zone, boundary,
                              active_hour=active_hour)


def choices(result):
    return tuple((item.branch, item.term.name) for item in result.candidates)


class SolarMonthsTests(unittest.TestCase):
    def test_bundled_table_matches_taipei_published_minutes_for_all_four_years(self):
        table = bundled_solar_terms()
        self.assertEqual(table.source, NAOJ_SOURCE)
        self.assertEqual(table.time_tolerance, timedelta(minutes=1))
        self.assertEqual(len(table.terms), 96)
        self.assertEqual(table.terms[0].utc_time, datetime(2024, 1, 5, 20, 49, tzinfo=UTC))
        self.assertEqual(table.terms[-1].utc_time, datetime(2027, 12, 22, 2, 42, tzinfo=UTC))
        # Taipei Astronomical Museum almanacs, east-120-degree time.
        published = {
            2024: (
                "01-06T04:49 01-20T22:07 02-04T16:27 02-19T12:13 03-05T10:23 03-20T11:06 "
                "04-04T15:02 04-19T22:00 05-05T08:10 05-20T21:00 06-05T12:10 06-21T04:51 "
                "07-06T22:20 07-22T15:44 08-07T08:09 08-22T22:55 09-07T11:11 09-22T20:44 "
                "10-08T03:00 10-23T06:15 11-07T06:20 11-22T03:56 12-06T23:17 12-21T17:21"
            ),
            2025: (
                "01-05T10:33 01-20T04:00 02-03T22:10 02-18T18:07 03-05T16:07 03-20T17:01 "
                "04-04T20:49 04-20T03:56 05-05T13:57 05-21T02:55 06-05T17:57 06-21T10:42 "
                "07-07T04:05 07-22T21:29 08-07T13:52 08-23T04:34 09-07T16:52 09-23T02:19 "
                "10-08T08:41 10-23T11:51 11-07T12:04 11-22T09:36 12-07T05:05 12-21T23:03"
            ),
            2026: (
                "01-05T16:23 01-20T09:45 02-04T04:02 02-18T23:52 03-05T21:59 03-20T22:46 "
                "04-05T02:40 04-20T09:39 05-05T19:49 05-21T08:37 06-05T23:48 06-21T16:25 "
                "07-07T09:57 07-23T03:13 08-07T19:43 08-23T10:19 09-07T22:41 09-23T08:05 "
                "10-08T14:29 10-23T17:38 11-07T17:52 11-22T15:23 12-07T10:53 12-22T04:50"
            ),
            2027: (
                "01-05T22:10 01-20T15:30 02-04T09:46 02-19T05:33 03-06T03:40 03-21T04:25 "
                "04-05T08:17 04-20T15:18 05-06T01:25 05-21T14:18 06-06T05:26 06-21T22:11 "
                "07-07T15:37 07-23T09:05 08-08T01:27 08-23T16:14 09-08T04:28 09-23T14:02 "
                "10-08T20:17 10-23T23:33 11-07T23:39 11-22T21:16 12-07T16:38 12-22T10:42"
            ),
        }
        expected = [
            datetime.fromisoformat(f"{year}-{value}+08:00").astimezone(UTC)
            for year, values in published.items() for value in values.split()
        ]
        self.assertEqual([term.utc_time for term in table.terms], expected)
        cold_dew = next(term for term in table.terms if term.utc_time == expected[18])
        self.assertEqual((cold_dew.longitude, cold_dew.name), (195, "寒露"))

    def test_twelve_month_branches_and_twelve_month_generals(self):
        table = bundled_solar_terms()
        expected_branches = iter("丑寅卯辰巳午未申酉戌亥子")
        expected_generals = iter("子亥戌酉申未午巳辰卯寅丑")
        for term in table.terms:
            if term.utc_time.year != 2026:
                continue
            with self.subTest(term=term.name):
                after = (term.utc_time + timedelta(minutes=10)).replace(tzinfo=None)
                result = resolve_solar_months(chart_at(after.isoformat(), "UTC"),
                                              month_general_boundary=INSTANT)
                if term.longitude in range(15, 360, 30):
                    self.assertEqual(result.month_branch.branch, next(expected_branches))
                    self.assertEqual(result.month_branch.candidates[0].term, term)
                else:
                    self.assertEqual(result.month_general.branch, next(expected_generals))
                    self.assertEqual(result.month_general.candidates[0].term, term)

    def test_jinzhen_and_instant_policies_take_different_generals_before_equinox(self):
        clock = chart_at("2026-03-20T09:00")
        civil_day = resolve_solar_months(clock)
        instant = resolve_solar_months(clock, month_general_boundary=INSTANT)
        self.assertEqual(choices(civil_day.month_general), (("戌", "春分"),))
        self.assertEqual(choices(instant.month_general), (("亥", "雨水"),))
        self.assertEqual(choices(civil_day.month_branch), (("卯", "惊蛰"),))
        self.assertEqual(civil_day.month_branch, instant.month_branch)
        plates = tuple(make_plate(result.month_general.branch, clock.selected_hour_branch)
                       for result in (civil_day, instant))
        self.assertNotEqual(plates[0].offset, plates[1].offset)

    def test_rain_water_same_instant_with_distinct_local_civil_dates(self):
        shanghai = chart_at("2026-02-18T22:30")
        tokyo = chart_at("2026-02-18T23:30", "Asia/Tokyo",
                         boundary=DayBoundary.ZI_START_23, active_hour=7)
        self.assertEqual(shanghai.utc_time, tokyo.utc_time)
        self.assertNotEqual(tokyo.local_time.date(), tokyo.pillar_date)
        self.assertEqual(tokyo.selected_hour_branch, "午")
        self.assertEqual(resolve_solar_months(shanghai).month_general.branch, "亥")
        self.assertEqual(resolve_solar_months(tokyo).month_general.branch, "子")
        later = resolve_solar_months(chart_at("2026-02-19T00:00", "Asia/Tokyo"))
        self.assertEqual(choices(later.month_general), (("亥", "雨水"),))

    def test_day_rollover_and_active_hour_do_not_change_solar_months(self):
        for civil_time in ("2026-02-18T23:30", "2026-06-05T23:48"):
            ordinary = chart_at(civil_time)
            other = chart_at(civil_time, boundary=DayBoundary.ZI_START_23, active_hour=4)
            self.assertNotEqual(ordinary.pillar_date, other.pillar_date)
            self.assertNotEqual(ordinary.selected_hour_branch, other.selected_hour_branch)
            self.assertEqual(resolve_solar_months(ordinary), resolve_solar_months(other))

    def test_minute_tolerance_keeps_both_month_general_candidates(self):
        before = chart_at("2026-03-20T22:44:59")
        lower = chart_at("2026-03-20T22:45")
        printed = chart_at("2026-03-20T22:46")
        upper = chart_at("2026-03-20T22:47")
        results = [resolve_solar_months(t, month_general_boundary=INSTANT).month_general
                   for t in (before, lower, printed, upper)]
        self.assertEqual([item.branch for item in results], ["亥", None, None, "戌"])
        self.assertEqual(choices(results[1]), (("亥", "雨水"), ("戌", "春分")))
        self.assertEqual(results[1], results[2])

    def test_month_branch_switch_stays_independent_of_month_general(self):
        before = resolve_solar_months(chart_at("2026-02-04T04:00:59"))
        uncertain = resolve_solar_months(chart_at("2026-02-04T04:02"))
        after = resolve_solar_months(chart_at("2026-02-04T04:03"))
        self.assertEqual((before.month_branch.branch, uncertain.month_branch.branch,
                          after.month_branch.branch), ("丑", None, "寅"))
        self.assertEqual(choices(uncertain.month_branch), (("丑", "小寒"), ("寅", "立春")))
        self.assertEqual({row.month_general.branch for row in (before, uncertain, after)}, {"子"})

    def test_whole_day_can_be_ambiguous_when_minute_tolerance_straddles_midnight(self):
        source = bundled_solar_terms()
        shifted = tuple(
            replace(term, utc_time=datetime(2026, 2, 18, 16, 0, tzinfo=UTC))
            if term.name == "雨水" and term.utc_time.year == 2026 else term
            for term in source.terms
        )
        table = SolarTermTable("TEST_ONLY_MIDNIGHT", source.time_tolerance, shifted)
        early_date = resolve_solar_months(chart_at("2026-02-18T12:00"), table=table)
        later_date = resolve_solar_months(chart_at("2026-02-19T00:00"), table=table)
        self.assertIsNone(early_date.month_general.branch)
        self.assertEqual(choices(early_date.month_general), (("子", "大寒"), ("亥", "雨水")))
        self.assertEqual(later_date.month_general.branch, "亥")

    def test_exact_input_changes_at_the_boundary(self):
        table = replace(bundled_solar_terms(), source="TEST_ONLY_EXACT", time_tolerance=timedelta(0))
        for wall, expected in (("2026-03-20T22:45:59.999999", "亥"), ("2026-03-20T22:46", "戌")):
            result = resolve_solar_months(chart_at(wall), month_general_boundary=INSTANT, table=table)
            self.assertEqual(result.month_general.branch, expected)

    def test_cross_year_months_and_explicit_coverage_limits(self):
        new_year = resolve_solar_months(chart_at("2026-01-01T12:00"))
        self.assertEqual(choices(new_year.month_branch), (("子", "大雪"),))
        self.assertEqual(choices(new_year.month_general), (("丑", "冬至"),))
        self.assertEqual(new_year.month_general.candidates[0].term.utc_time.year, 2025)
        self.assertEqual(new_year.calendar_timezone_key, "Asia/Shanghai")
        self.assertEqual(new_year.term_source, NAOJ_SOURCE)
        for wall in ("2023-12-01T12:00", "2024-01-01T12:00", "2028-01-01T12:00"):
            with self.assertRaisesRegex(ValueError, "bracketing"):
                resolve_solar_months(chart_at(wall))

    def test_invalid_term_tables_are_rejected(self):
        source = bundled_solar_terms()
        with self.assertRaisesRegex(ValueError, "longitude"):
            SolarTerm(30.0, source.terms[0].utc_time)
        with self.assertRaisesRegex(ValueError, "UTC"):
            SolarTerm(30, datetime(2026, 4, 20))
        with self.assertRaisesRegex(ValueError, "skipped"):
            replace(source, terms=source.terms[:2] + source.terms[3:])
        with self.assertRaisesRegex(ValueError, "time sequence"):
            replace(source, terms=source.terms[:2] + tuple(
                replace(term, utc_time=term.utc_time + timedelta(days=365))
                for term in source.terms[2:]
            ))
        with self.assertRaisesRegex(ValueError, "time tolerance"):
            replace(source, time_tolerance=-timedelta(seconds=1))
