"""Clock boundaries, archived chart time examples, and independent day counts."""

import unittest
from datetime import UTC, date, datetime, timedelta

from daliuren.chart_time import DayBoundary, HourSource, resolve_chart_time, sexagenary_day
from daliuren.foundation import make_plate
from daliuren.generals import build_general_plate


class ChartTimeTests(unittest.TestCase):
    def test_pmo_almanac_and_archived_modern_case_days(self):
        # PMO 2024 panel (January/March), sxwnl April cross-check, and SESSION-0159.
        examples = (
            (date(2024, 1, 1), "甲子"),
            (date(2024, 1, 10), "癸酉"),
            (date(2024, 1, 11), "甲戌"),
            (date(2024, 3, 1), "甲子"),
            (date(2024, 4, 1), "乙未"),
            (date(2003, 11, 19), "丙申"),
            (date(2003, 12, 19), "丙寅"),
        )
        for civil_date, day in examples:
            with self.subTest(civil_date=civil_date):
                self.assertEqual(sexagenary_day(civil_date), tuple(day))

    def test_independent_usno_date_count_over_299_years(self):
        # USNO's 1801–2099 formula evaluated at noon, including pre-March 1900.
        anchor_jdn = 2460311
        stems, branches = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
        start, end = date(1801, 1, 1), date(2099, 12, 31)
        for offset in range((end - start).days + 1):
            current = start + timedelta(days=offset)
            year, month, day = current.year, current.month, current.day
            jdn = (367 * year - 7 * (year + (month + 9) // 12) // 4 + 275 * month // 9
                   + day + 1721014 + (100 * year + month <= 190002))
            self.assertEqual(sexagenary_day(current),
                             (stems[(jdn - anchor_jdn) % 10], branches[(jdn - anchor_jdn) % 12]))

    def test_two_day_boundaries_independent_of_hour_branch(self):
        for clock, midnight_day, zi_start_day, branch in (
            (datetime(2023, 12, 31, 22, 59, 59), "癸亥", "癸亥", "亥"),
            (datetime(2023, 12, 31, 23), "癸亥", "甲子", "子"),
            (datetime(2024, 1, 1), "甲子", "甲子", "子"),
            (datetime(2024, 1, 1, 1), "甲子", "甲子", "丑"),
        ):
            midnight = resolve_chart_time(clock, "Asia/Shanghai", DayBoundary.MIDNIGHT)
            zi_start = resolve_chart_time(clock, "Asia/Shanghai", DayBoundary.ZI_START_23)
            self.assertEqual(midnight.day_stem + midnight.day_branch, midnight_day)
            self.assertEqual(zi_start.day_stem + zi_start.day_branch, zi_start_day)
            self.assertEqual(midnight.clock_hour_branch, branch)
            self.assertEqual(zi_start.clock_hour_branch, branch)
            self.assertEqual(midnight.utc_time, zi_start.utc_time)

        leap = resolve_chart_time(datetime(2024, 2, 28, 23), "UTC", DayBoundary.ZI_START_23)
        self.assertEqual(leap.local_time.date(), date(2024, 2, 28))
        self.assertEqual(leap.pillar_date, date(2024, 2, 29))

    def test_each_civil_clock_hour(self):
        hour_branches = "子丑丑寅寅卯卯辰辰巳巳午午未未申申酉酉戌戌亥亥子"
        for hour, branch in enumerate(hour_branches):
            for minute, second in ((0, 0), (59, 59)):
                clock = datetime(2024, 1, 1, hour, minute, second)
                resolved = resolve_chart_time(clock, "UTC", DayBoundary.MIDNIGHT)
                self.assertEqual(resolved.clock_hour_branch, branch)
                self.assertEqual(resolved.selected_hour_branch, branch)
                self.assertEqual(resolved.hour_source, HourSource.CLOCK)

    def test_all_active_numbers_preserve_the_actual_time_and_day(self):
        clock = datetime(2024, 1, 1, 16)
        baseline = resolve_chart_time(clock, "Asia/Tokyo", DayBoundary.MIDNIGHT)
        for number, branch in enumerate("子丑寅卯辰巳午未申酉戌亥", 1):
            active = resolve_chart_time(clock, "Asia/Tokyo", DayBoundary.MIDNIGHT,
                                        active_hour=number)
            self.assertEqual((active.clock_hour_branch, active.selected_hour_branch), ("申", branch))
            self.assertEqual((active.hour_source, active.active_number),
                             (HourSource.ACTIVE_NUMBER, number))
            self.assertEqual((active.pillar_date, active.day_stem, active.day_branch, active.utc_time),
                             (baseline.pillar_date, baseline.day_stem, baseline.day_branch,
                              baseline.utc_time))

    def test_jinzhen_p17_active_hour_drives_general_day_or_night(self):
        for hour, active_hour, clock_branch, selected_branch, actual, selected in (
            (16, 1, "申", "子", "DAY", "NIGHT"),
            (2, "卯", "丑", "卯", "NIGHT", "DAY"),
        ):
            chart = resolve_chart_time(datetime(2024, 1, 1, hour), "Asia/Shanghai",
                                       DayBoundary.MIDNIGHT, active_hour=active_hour)
            self.assertEqual((chart.clock_hour_branch, chart.selected_hour_branch),
                             (clock_branch, selected_branch))
            for branch, expected in ((chart.clock_hour_branch, actual),
                                     (chart.selected_hour_branch, selected)):
                plate = make_plate("子", branch)
                generals = build_general_plate(chart.day_stem, chart.day_branch, plate)
                self.assertEqual(generals.day_night, expected)

    def test_same_utc_instant_can_have_two_local_pillar_dates(self):
        shanghai = resolve_chart_time(datetime(2024, 1, 1, 0, 30), "Asia/Shanghai",
                                      DayBoundary.MIDNIGHT)
        los_angeles = resolve_chart_time(datetime(2023, 12, 31, 8, 30), "America/Los_Angeles",
                                         DayBoundary.MIDNIGHT)
        self.assertEqual(shanghai.utc_time, los_angeles.utc_time)
        self.assertEqual(shanghai.utc_time, datetime(2023, 12, 31, 16, 30, tzinfo=UTC))
        self.assertEqual((shanghai.day_stem, shanghai.day_branch), ("甲", "子"))
        self.assertEqual((los_angeles.day_stem, los_angeles.day_branch), ("癸", "亥"))

    def test_repeated_clock_reading_retains_the_chosen_fold(self):
        wall = datetime(2024, 11, 3, 1, 30)
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            resolve_chart_time(wall, "America/New_York", DayBoundary.MIDNIGHT)
        first = resolve_chart_time(wall, "America/New_York", DayBoundary.MIDNIGHT, fold=0)
        second = resolve_chart_time(wall, "America/New_York", DayBoundary.MIDNIGHT, fold=1)
        self.assertEqual(first.utc_time, datetime(2024, 11, 3, 5, 30, tzinfo=UTC))
        self.assertEqual(second.utc_time, datetime(2024, 11, 3, 6, 30, tzinfo=UTC))
        self.assertEqual((first.local_time.fold, second.local_time.fold), (0, 1))
        self.assertEqual(first.selected_hour_branch, second.selected_hour_branch)

    def test_skipped_clock_reading_cannot_be_forced(self):
        for zone, wall in (("America/New_York", datetime(2024, 3, 10, 2, 30)),
                           ("Pacific/Apia", datetime(2011, 12, 30, 12))):
            for fold in (None, 0, 1):
                with self.assertRaisesRegex(ValueError, "gap"):
                    resolve_chart_time(wall, zone, DayBoundary.MIDNIGHT, fold=fold)

    def test_invalid_or_conflicting_inputs(self):
        clock = datetime(2024, 1, 1)
        for active in (0, 13, True, 1.0, "1", "甲"):
            with self.assertRaises(ValueError):
                resolve_chart_time(clock, "UTC", DayBoundary.MIDNIGHT, active_hour=active)
        for fold in (1, 2, True):
            with self.assertRaises(ValueError):
                resolve_chart_time(clock, "UTC", DayBoundary.MIDNIGHT, fold=fold)
        with self.assertRaises(ValueError):
            resolve_chart_time(clock.replace(tzinfo=UTC), "UTC", DayBoundary.MIDNIGHT)
        with self.assertRaises(ValueError):
            resolve_chart_time(clock, "Unknown/Place", DayBoundary.MIDNIGHT)
        with self.assertRaises(ValueError):
            resolve_chart_time(clock, "UTC", "UNREVIEWED")
        with self.assertRaises(ValueError):
            sexagenary_day(clock)
