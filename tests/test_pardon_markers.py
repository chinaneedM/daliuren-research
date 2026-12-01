"""Pardon tables, independent predicates and 8640 abstract chart comparisons."""
import unittest
from collections import Counter
from datetime import datetime
from itertools import product

from daliuren.calendar_markers import calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.pardon_markers import PardonKind, build_pardon_markers, pardons_for_scenario
from daliuren.seasonal_markers import Season
from daliuren.solar_months import resolve_solar_months
from daliuren.structure import build_chart_structure

MONTHS = "寅卯辰巳午未申酉戌亥子丑"
STEMS = "甲乙丙丁戊己庚辛壬癸"


class PardonTests(unittest.TestCase):
    def test_full_tables(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        for i, m in enumerate(MONTHS):
            r = build_pardon_markers(chart, month_branch=m)
            self.assertEqual(r.jinzhen_grace.position.branch, "戌丑辰未酉卯子午寅申巳亥"[i])
            self.assertEqual(r.cunyan_grace.position.branch, "未酉亥丑卯巳未酉亥丑卯巳"[i])
            self.assertNotEqual(r.jinzhen_grace.position, r.cunyan_grace.position)
            self.assertEqual(r.seasonal_pardon.position.branch, "寅午申子"[i//3])
            self.assertEqual(r.required_pardon_stem, "戊甲戊甲"[i//3])
            self.assertEqual(len(r.recorded_variants), int(m == "丑"))
            if r.recorded_variants:
                self.assertEqual(r.recorded_variants[0].recorded_branch, "丑")

    def test_missing_month_season_and_conflicts(self):
        chart = build_chart_structure("甲", "子", make_plate("辰", "子"))
        r = build_pardon_markers(chart)
        self.assertIsNone(r.seasonal_pardon)
        self.assertIsNone(r.matches_xun_stem)
        self.assertIsNone(r.is_pardon_day)
        self.assertIsNone(r.jinzhen_grace)
        self.assertIsNone(r.cunyan_grace)
        self.assertEqual(r.pardon_slots(("子", "丑")), (None, None))
        self.assertEqual(r.markers(grace_rule=PardonKind.JINZHEN_GRACE), ())
        r = build_pardon_markers(chart, season=Season.WINTER)
        self.assertTrue(r.matches_xun_stem)
        self.assertTrue(r.is_pardon_day)
        self.assertIsNone(r.jinzhen_grace)
        self.assertEqual(r.pardon_slots(("子", "丑")), (True, False))
        for kwargs in ({"month_branch": "甲"}, {"season": "冬"},
                       {"season": Season.SPRING, "month_branch": "丑"}):
            with self.assertRaises(ValueError):
                build_pardon_markers(chart, **kwargs)

    def test_three_predicates_are_distinct(self):
        for stem, branch, expected in (("戊", "寅", (True, True)),
                                       ("甲", "戌", (True, False)),
                                       ("甲", "子", (False, False)),
                                       ("甲", "辰", (False, False))):
            chart = build_chart_structure(stem, branch, make_plate("午", "辰"))
            r = build_pardon_markers(chart, season=Season.SPRING)
            self.assertEqual((r.matches_xun_stem, r.is_pardon_day), expected)
            self.assertEqual(r.pardon_slots(("寅", "子", "寅")), (True, False, True))
            self.assertEqual(r.pardon_slots(("寅", "子", "寅"), require_xun_stem=True),
                             (expected[0], False, expected[0]))
            self.assertEqual(r.seasonal_pardon.position.earth_palace, "子")
        # 甲辰旬寅空; do not substitute the 五子元遁 stem.
        self.assertTrue(r.seasonal_pardon.palace_labels.is_xun_void)

    def test_separate_projections_and_shared_palace(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        r = build_pardon_markers(chart, month_branch="申")
        self.assertEqual(r.jinzhen_grace.position.branch, "子")
        self.assertEqual(r.cunyan_grace.position.branch, "未")
        self.assertIn(r.jinzhen_grace, r.for_heaven("子", grace_rule=PardonKind.JINZHEN_GRACE))
        self.assertNotIn(r.jinzhen_grace, r.markers(grace_rule=PardonKind.CUNYAN_GRACE))
        r = build_pardon_markers(chart, month_branch="戌")
        self.assertEqual(r.jinzhen_grace.position.branch, "寅")
        r = build_pardon_markers(chart, month_branch="亥")
        self.assertEqual(r.seasonal_pardon.position.branch, "子")
        # Winter 亥月 tables differ. Repeat slots preserve order.
        p = r.project(("子", "申", "子"), grace_rule=PardonKind.JINZHEN_GRACE)
        self.assertEqual(p[0], p[2])
        with self.assertRaises(ValueError):
            r.markers(grace_rule=PardonKind.SEASONAL_PARDON)
        with self.assertRaises(ValueError):
            r.pardon_slots(("甲",))

    def test_solar_month_season_boundary(self):
        clock = resolve_chart_time(datetime(2026, 2, 4, 4, 2), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        scenarios = calendar_marker_scenarios("甲", "子", "辰", resolve_solar_months(clock))
        results = tuple(pardons_for_scenario(x) for x in scenarios)
        self.assertEqual([(r.month_branch, r.seasonal_pardon.position.branch,
                           r.jinzhen_grace.position.branch, r.cunyan_grace.position.branch,
                           r.is_pardon_day) for r in results],
                         [("丑", "子", "亥", "巳", True),
                          ("寅", "寅", "戌", "未", False)])

    def test_8640_reference_masks(self):
        grace, pardon = Counter(), Counter()
        day_match = xun_match = 0
        for day, d in product(range(60), range(12)):
            chart = build_chart_structure(STEMS[day%10], BRANCHES[day%12],
                                          make_plate(BRANCHES[d], "子"))
            uppers = tuple(item.lesson.upper_branch for item in chart.lessons)
            for m in MONTHS:
                r = build_pardon_markers(chart, month_branch=m)
                grace[r.jinzhen_grace.position.branch in uppers,
                      r.cunyan_grace.position.branch in uppers] += 1
                pardon[any(r.pardon_slots(uppers)),
                       any(r.pardon_slots(uppers, require_xun_stem=True))] += 1
                day_match += r.is_pardon_day
                xun_match += r.matches_xun_stem
                for rule in (PardonKind.JINZHEN_GRACE, PardonKind.CUNYAN_GRACE):
                    for item in r.markers(grace_rule=rule):
                        self.assertEqual(item.position.earth_palace,
                            BRANCHES[(BRANCHES.index(item.position.branch)-d)%12])
                        self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
        self.assertEqual(grace, {(False,False):4116, (True,False):1878,
                                 (False,True):1989, (True,True):657})
        self.assertEqual(pardon, {(False,False):6198, (True,False):2010, (True,True):432})
        self.assertEqual((day_match, xun_match), (144, 1440))
