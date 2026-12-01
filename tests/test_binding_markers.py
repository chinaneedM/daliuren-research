"""Jinzhen p246 five markers, dependency, fragments and abstract finite-domain checks."""
import unittest
from collections import Counter
from datetime import datetime
from itertools import product

from daliuren.binding_markers import BindingKind, BindingSource, build_binding_markers, bindings_for_scenario
from daliuren.calendar_markers import build_calendar_markers, calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.seasonal_markers import Season
from daliuren.solar_months import resolve_solar_months
from daliuren.structure import build_chart_structure

MONTHS = "寅卯辰巳午未申酉戌亥子丑"
STEMS = "甲乙丙丁戊己庚辛壬癸"
ROWS = (
    "卯酉卯亥巳", "子午卯午子", "酉卯卯丑未", "午子午申寅",
    "卯酉午卯酉", "子午午戌辰", "酉卯酉巳亥", "午子酉子午",
    "卯酉酉未丑", "子午子寅申", "酉卯子酉卯", "午子子辰戌",
)


class BindingTests(unittest.TestCase):
    def test_all_months_and_dependency_sources(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        for m, expected in zip(MONTHS, ROWS):
            r = build_binding_markers(chart, month_branch=m)
            self.assertEqual(tuple(x.position.branch for x in r.markers), tuple(expected))
            self.assertEqual(tuple(x.kind for x in r.markers), tuple(BindingKind))
            self.assertEqual(r.long_cord.derived_from, BindingKind.HANGING_CORD)
            self.assertEqual(r.hook.derived_from, BindingKind.TWIST)
            self.assertEqual(r.silk.source, BindingSource.SEASON)
            self.assertEqual(r.twist.source, BindingSource.MONTH)
            cal = build_calendar_markers(chart, month_branch=m)
            self.assertEqual(r.twist.position, cal.month_break_jinzhen_p246.position)
            self.assertNotEqual(r.twist.position, cal.month_break_opposition.position)
            self.assertEqual(r.twist.palace_labels, cal.month_break_jinzhen_p246.palace_labels)

    def test_missing_inputs_and_partial_season(self):
        chart = build_chart_structure("甲", "子", make_plate("午", "辰"))
        r = build_binding_markers(chart)
        self.assertEqual(r.markers, ())
        self.assertEqual(r.unknown_kinds, tuple(BindingKind))
        self.assertEqual(r.hits(("子",)).unknown_kinds, tuple(BindingKind))
        r = build_binding_markers(chart, season=Season.AUTUMN)
        self.assertEqual(r.markers, (r.silk,))
        self.assertEqual(r.silk.position.branch, "酉")
        self.assertEqual(len(r.unknown_kinds), 4)
        for kwargs in ({"month_branch": "甲"}, {"season": "秋"},
                       {"month_branch": "寅", "season": Season.AUTUMN}):
            with self.assertRaises(ValueError):
                build_binding_markers(chart, **kwargs)

    def test_archived_fragments_not_complete_rules(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        for m, expected in (
            ("申", {("绞神", "卯", "0432"), ("勾神", "酉", "0432")}),
            ("酉", {("绞神", "戌", "0432"), ("绞神", "酉", "0432"),
                    ("勾神", "辰", "0432"), ("绞神", "戌", "0433"), ("勾神", "辰", "0433")}),
            ("戌", {("绞神", "巳", "0432"), ("勾神", "亥", "0432"),
                    ("悬索", "卯", "0432"), ("长绳", "卯", "0432")}),
        ):
            r = build_binding_markers(chart, month_branch=m)
            self.assertEqual({(x.kind.value, x.recorded_branch, x.witness_id[-4:])
                              for x in r.recorded_readings}, expected)
            self.assertEqual(tuple(x.position.branch for x in r.markers),
                             tuple(ROWS[MONTHS.index(m)]))
        self.assertEqual(build_binding_markers(chart, month_branch="寅").recorded_readings, ())

    def test_grouping_and_repeat_slots(self):
        chart = build_chart_structure("甲", "子", make_plate("辰", "子"))
        r = build_binding_markers(chart, month_branch="卯")
        hits = r.hits(("子", "午", "子"))
        self.assertEqual((hits.label_count, hits.position_count), (4, 2))
        self.assertEqual(hits.unknown_kinds, ())
        self.assertEqual(r.project(("子", "午", "子"))[0], r.project(("子", "午", "子"))[2])
        for group in hits.groups:
            self.assertTrue(all(x.palace_labels is group.palace_labels for x in group.markers))
        with self.assertRaises(ValueError):
            r.hits(("甲",))

    def test_month_boundary_recomputes_each_candidate(self):
        clock = resolve_chart_time(datetime(2026, 2, 4, 4, 2), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        scenarios = calendar_marker_scenarios("甲", "子", "辰", resolve_solar_months(clock))
        results = tuple(bindings_for_scenario(x) for x in scenarios)
        self.assertEqual([(r.month_branch, tuple(x.position.branch for x in r.markers)) for r in results],
                         [("丑", tuple(ROWS[-1])), ("寅", tuple(ROWS[0]))])

    def test_full_month_groups_and_pairwise_matrix(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        results = tuple(build_binding_markers(chart, month_branch=m) for m in MONTHS)
        self.assertEqual(Counter(len(r.groups) for r in results), {3: 4, 4: 8})
        matrix = [[sum(r.markers[i].position == r.markers[j].position for r in results)
                   for j in range(5)] for i in range(5)]
        self.assertEqual(matrix, [[12,0,4,2,2],[0,12,4,2,2],[4,4,12,0,0],
                                  [2,2,0,12,0],[2,2,0,0,12]])

    def test_8640_four_lesson_scope(self):
        raw = distinct = repeated = 0
        distribution = Counter()
        for day, d, m in product(range(60), range(12), MONTHS):
            chart = build_chart_structure(STEMS[day%10], BRANCHES[day%12],
                                          make_plate(BRANCHES[d], "子"))
            r = build_binding_markers(chart, month_branch=m)
            hits = r.hits(tuple(x.lesson.upper_branch for x in chart.lessons))
            raw += hits.label_count
            distinct += hits.position_count
            repeated += hits.label_count > hits.position_count
            distribution[hits.label_count] += 1
            for item in r.markers:
                self.assertEqual(item.position.earth_palace,
                                 BRANCHES[(BRANCHES.index(item.position.branch)-d)%12])
                self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
        self.assertEqual((raw, distinct, repeated), (12810, 9370, 3240))
        self.assertEqual(distribution, {0:2180,1:2220,2:2550,3:1330,4:300,5:60})
