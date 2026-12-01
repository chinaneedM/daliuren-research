"""Calendar marker provenance, boundary alternatives and position tests."""
import unittest
from datetime import datetime
from itertools import product

from daliuren.calendar_markers import (
    CalendarKind, CalendarSource, build_calendar_markers, calendar_marker_scenarios,
)
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.solar_months import MonthGeneralBoundary, resolve_solar_months
from daliuren.structure import PairRelation, branch_relations, build_chart_structure


def solar(wall, instant=False):
    time = resolve_chart_time(datetime.fromisoformat(wall), "Asia/Shanghai", DayBoundary.MIDNIGHT)
    kwargs = {"month_general_boundary": MonthGeneralBoundary.TERM_INSTANT_CANDIDATE} if instant else {}
    return resolve_solar_months(time, **kwargs)


class CalendarMarkerTests(unittest.TestCase):
    def test_missing_inputs_and_selected_general(self):
        chart = build_chart_structure("甲", "子", make_plate("戌", "辰"))
        result = build_calendar_markers(chart)
        self.assertIsNone(result.year)
        self.assertIsNone(result.year_break)
        self.assertIsNone(result.month)
        self.assertIsNone(result.month_break_opposition)
        self.assertIsNone(result.month_break_jinzhen_p246)
        self.assertEqual(result.markers, (result.month_general,))
        self.assertEqual(result.month_general.position.earth_palace, "辰")
        self.assertEqual(result.month_general.aliases, ("太阳",))

    def test_all_year_month_pairs_and_offsets(self):
        for y, m, g in product(BRANCHES, BRANCHES, BRANCHES):
            chart = build_chart_structure("丁", "酉", make_plate(g, "子"))
            result = build_calendar_markers(chart, current_year_branch=y, month_branch=m)
            yi, mi = BRANCHES.index(y), BRANCHES.index(m)
            self.assertEqual(result.year.position.branch, y)
            self.assertEqual(result.year_break.position.branch, BRANCHES[(yi + 6) % 12])
            self.assertEqual(result.month.position.branch, m)
            self.assertEqual(result.month_break_opposition.position.branch, BRANCHES[(mi + 6) % 12])
            six_break = result.month_break_jinzhen_p246.position.branch
            self.assertEqual(six_break, BRANCHES[(mi + (-3 if mi % 2 == 0 else 3)) % 12])
            self.assertIn(PairRelation.BREAK, branch_relations(m, six_break).symmetric)
            self.assertNotEqual(six_break, result.month_break_opposition.position.branch)
            self.assertEqual(result.year.source, result.year_break.source)
            self.assertEqual(result.month.source, result.month_break_opposition.source)
            self.assertEqual(result.month.source, result.month_break_jinzhen_p246.source)
            for item in result.markers:
                self.assertEqual(item.position.earth_palace, chart.plate.earth_under(item.position.branch))
                self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
            self.assertEqual(result.month_general.position.earth_palace, "子")

    def test_p202_year_break_and_month_position(self):
        chart = build_chart_structure("丁", "酉", make_plate("子", "戌"))
        result = build_calendar_markers(chart, current_year_branch="巳", month_branch="丑")
        self.assertEqual(result.year_break.position.branch, "亥")
        self.assertEqual(result.month.position.branch, "丑")
        self.assertEqual(result.month_break_opposition.position.branch, "未")
        self.assertEqual(result.month_break_jinzhen_p246.position.branch, "辰")

    def test_same_position_does_not_duplicate_void_source(self):
        chart = build_chart_structure("甲", "子", make_plate("戌", "辰"))
        result = build_calendar_markers(chart, current_year_branch="辰", month_branch="戌")
        items = result.for_heaven("戌")
        self.assertEqual({item.kind for item in items},
                         {CalendarKind.YEAR_BREAK, CalendarKind.MONTH, CalendarKind.MONTH_GENERAL})
        self.assertEqual({item.source for item in items}, set(CalendarSource))
        self.assertTrue(all(item.palace_labels is items[0].palace_labels for item in items))
        self.assertEqual(result.project(("戌", "子", "戌"))[0],
                         result.project(("戌", "子", "戌"))[2])

    def test_month_boundary_preserves_both_pairs(self):
        result = calendar_marker_scenarios("甲", "子", "辰", solar("2026-02-04T04:02"))
        self.assertEqual([(row.month_term.branch, row.general_term.branch) for row in result],
                         [("丑", "子"), ("寅", "子")])
        self.assertEqual([row.markers.month_break_opposition.position.branch for row in result],
                         ["未", "申"])
        self.assertEqual([row.markers.month_break_jinzhen_p246.position.branch for row in result],
                         ["辰", "亥"])
        self.assertEqual(result[0].chart.plate, result[1].chart.plate)
        self.assertTrue(all(row.markers.year is None for row in result))

    def test_general_boundary_rebuilds_plate_instead_of_relabeling(self):
        months = solar("2026-03-20T22:46", instant=True)
        result = calendar_marker_scenarios("甲", "子", "辰", months, current_year_branch="午")
        self.assertEqual([(row.month_term.branch, row.general_term.branch) for row in result],
                         [("卯", "亥"), ("卯", "戌")])
        self.assertEqual([row.markers.month_general.position.earth_palace for row in result],
                         ["辰", "辰"])
        self.assertNotEqual(result[0].chart.plate, result[1].chart.plate)
        self.assertNotEqual(result[0].markers.year.position, result[1].markers.year.position)
        self.assertTrue(all(row.solar_months is months for row in result))

    def test_explicit_selection_and_conflicts(self):
        months = solar("2026-02-04T04:02")
        selected = calendar_marker_scenarios("甲", "子", "辰", months, supplied_month_branch="寅")
        self.assertEqual(len(selected), 1)
        self.assertEqual(selected[0].markers.month_branch, "寅")
        for kwargs in ({"supplied_month_branch": "卯"}, {"supplied_month_general": "亥"}):
            with self.assertRaises(ValueError):
                calendar_marker_scenarios("甲", "子", "辰", months, **kwargs)
        chart = selected[0].chart
        for kwargs in ({"current_year_branch": "甲"}, {"month_branch": "乙"}):
            with self.assertRaises(ValueError):
                build_calendar_markers(chart, **kwargs)
