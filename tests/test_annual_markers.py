"""Year-marker offsets, aliases, direction conflict and exhaustive placement."""
import unittest
from datetime import datetime
from itertools import product

from daliuren.annual_markers import AnnualKind, annual_for_scenario, build_annual_markers
from daliuren.calendar_markers import CalendarKind, build_calendar_markers, calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.solar_months import MonthGeneralBoundary, resolve_solar_months
from daliuren.structure import build_chart_structure

STEMS = "甲乙丙丁戊己庚辛壬癸"


class AnnualTests(unittest.TestCase):
    def test_all_year_tables(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        for i, y in enumerate(BRANCHES):
            r = build_annual_markers(chart, current_year_branch=y)
            self.assertEqual(r.year.position.branch, y)
            self.assertEqual(r.year_break.position.branch, BRANCHES[(i+6)%12])
            self.assertEqual(r.year_break.aliases, ("大耗",))
            self.assertEqual(r.mourning_gate.position.branch, BRANCHES[(i+2)%12])
            self.assertEqual(r.condolence.position.branch, BRANCHES[(i-2)%12])
            self.assertEqual(r.old_year.position.branch, BRANCHES[(i-1)%12])
            self.assertEqual(r.direction_candidate.mourning_gate.position, r.condolence.position)
            self.assertEqual(r.direction_candidate.condolence.position, r.mourning_gate.position)
            self.assertEqual(len(r.markers), 5)
            self.assertEqual(len({x.position for x in r.markers}), 5)

    def test_unknown_year_and_invalid_input(self):
        chart = build_chart_structure("甲", "子", make_plate("辰", "子"))
        r = build_annual_markers(chart)
        self.assertEqual(r.markers, ())
        self.assertIsNone(r.year)
        self.assertIsNone(r.year_break)
        self.assertIsNone(r.old_year)
        self.assertIsNone(r.mourning_gate)
        self.assertIsNone(r.condolence)
        self.assertIsNone(r.direction_candidate)
        with self.assertRaises(ValueError):
            build_annual_markers(chart, current_year_branch="甲")
        with self.assertRaises(ValueError):
            r.for_heaven("甲")

    def test_p126_direction_difference(self):
        chart = build_chart_structure("丙", "寅", make_plate("寅", "戌"))
        r = build_annual_markers(chart, current_year_branch="未")
        self.assertEqual((r.mourning_gate.position.branch, r.condolence.position.branch),
                         ("酉", "巳"))
        alt = r.direction_candidate
        self.assertEqual((alt.mourning_gate.position.branch, alt.condolence.position.branch),
                         ("巳", "酉"))
        self.assertEqual(alt.source_pages, (126, 246))
        self.assertEqual(alt.status, "UNRESOLVED_REVERSED_DIRECTION_HYPOTHESIS")
        self.assertEqual(r.for_heaven("酉"), (r.mourning_gate,))
        self.assertNotIn(alt.condolence, r.markers)

    def test_p202_suipo_dahao_one_record(self):
        chart = build_chart_structure("丁", "酉", make_plate("子", "戌"))
        r = build_annual_markers(chart, current_year_branch="巳")
        cal = build_calendar_markers(chart, current_year_branch="巳", month_branch="丑")
        self.assertEqual(r.year_break, cal.year_break)
        self.assertEqual(r.for_heaven("亥"), (r.year_break,))
        self.assertEqual(r.year_break.kind, CalendarKind.YEAR_BREAK)
        self.assertEqual(r.year_break.position.earth_palace, "酉")
        self.assertEqual(r.project(("亥", "子", "亥"))[0], r.project(("亥", "子", "亥"))[2])

    def test_general_boundary_and_missing_year(self):
        clock = resolve_chart_time(datetime(2026,3,20,22,46), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        months = resolve_solar_months(clock, month_general_boundary=MonthGeneralBoundary.TERM_INSTANT_CANDIDATE)
        rows = calendar_marker_scenarios("甲", "子", "辰", months, current_year_branch="午")
        r = tuple(annual_for_scenario(row) for row in rows)
        self.assertEqual(len(r), 2)
        self.assertEqual(r[0].old_year.position.branch, "巳")
        self.assertEqual(r[1].old_year.position.branch, "巳")
        self.assertNotEqual(r[0].old_year.position.earth_palace, r[1].old_year.position.earth_palace)
        self.assertTrue(all(not annual_for_scenario(row).markers for row in
                            calendar_marker_scenarios("甲", "子", "辰", months)))

    def test_all_8640_chart_year_combinations(self):
        for day, d, i in product(range(60), range(12), range(12)):
            chart = build_chart_structure(STEMS[day%10], BRANCHES[day%12],
                                          make_plate(BRANCHES[d], "子"))
            r = build_annual_markers(chart, current_year_branch=BRANCHES[i])
            self.assertEqual(tuple(x.position.branch for x in r.markers),
                             tuple(BRANCHES[(i+j)%12] for j in (0,6,2,-2,-1)))
            for item in r.markers:
                self.assertEqual(item.position.earth_palace,
                                 BRANCHES[(BRANCHES.index(item.position.branch)-d)%12])
                self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
            self.assertEqual(r.direction_candidate.mourning_gate.position, r.condolence.position)
            self.assertEqual(r.direction_candidate.condolence.position, r.mourning_gate.position)
