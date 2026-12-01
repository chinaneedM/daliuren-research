"""Archived source witnesses and finite-domain checks for month qi."""
import unittest
from collections import Counter
from datetime import datetime
from itertools import product

from daliuren.calendar_markers import CalendarSource, calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.lifecycle import LifeStage, build_lifecycle
from daliuren.month_qi import (
    MonthQiKind, QiRelation, build_month_qi, month_qi_for_scenario,
)
from daliuren.solar_months import resolve_solar_months
from daliuren.structure import build_chart_structure

STEMS = "甲乙丙丁戊己庚辛壬癸"
MONTHS = "寅卯辰巳午未申酉戌亥子丑"


class MonthQiTests(unittest.TestCase):
    def test_full_month_tables_and_three_relations(self):
        chart = build_chart_structure("甲", "子", make_plate("戌", "辰"))
        counts = Counter()
        for m, life, death in zip(MONTHS, "子丑寅卯辰巳午未申酉戌亥",
                                  "午未申酉戌亥子丑寅卯辰巳"):
            result = build_month_qi(chart, month_branch=m)
            self.assertEqual((result.life_qi.position.branch, result.death_qi.position.branch),
                             (life, death))
            self.assertEqual(result.life_qi.kind, MonthQiKind.LIFE_QI)
            self.assertEqual(result.death_qi.kind, MonthQiKind.DEATH_QI)
            for item in result.markers:
                self.assertEqual((item.month_branch, item.source), (m, CalendarSource.MONTH_BRANCH))
            counts[result.relation] += 1
            expected = (QiRelation.LIFE_OVERCOMES_DEATH if m in "寅戌亥丑" else
                        QiRelation.DEATH_OVERCOMES_LIFE if m in "辰巳未申" else
                        QiRelation.SAME_ELEMENT)
            self.assertEqual(result.relation, expected)
        self.assertEqual(counts, {rule: 4 for rule in QiRelation})

    def test_missing_month_does_not_guess_from_month_general(self):
        chart = build_chart_structure("甲", "子", make_plate("戌", "辰"))
        result = build_month_qi(chart)
        self.assertIsNone(result.month_branch)
        self.assertIsNone(result.life_qi)
        self.assertIsNone(result.death_qi)
        self.assertIsNone(result.relation)
        self.assertEqual(result.markers, ())
        self.assertEqual(result.recorded_variants, ())
        with self.assertRaises(ValueError):
            build_month_qi(chart, month_branch="甲")
        with self.assertRaises(ValueError):
            result.for_heaven("甲")

    def test_eighth_month_variant_is_separate_not_a_second_default_marker(self):
        chart = build_chart_structure("辛", "未", make_plate("辰", "午"))
        result = build_month_qi(chart, month_branch="酉")
        self.assertEqual(result.life_qi.position.branch, "未")
        self.assertEqual(result.death_qi.position.branch, "丑")
        self.assertEqual(len(result.recorded_variants), 1)
        variant = result.recorded_variants[0]
        self.assertEqual((variant.position.branch, variant.witness_id), ("午", "DLR-WIT-0429"))
        self.assertEqual(result.for_heaven("午"), ())
        self.assertEqual(build_month_qi(chart, month_branch="申").recorded_variants, ())

    def test_p126_bingyin_two_lifecycle_deaths_not_month_death(self):
        chart = build_chart_structure("丙", "寅", make_plate("寅", "戌"))
        result = build_month_qi(chart, month_branch="子")
        phases = build_lifecycle(chart)
        a, c = chart.lessons[0].lesson.upper_branch, chart.lessons[2].lesson.upper_branch
        self.assertEqual((a, c), ("酉", "午"))
        self.assertEqual(phases.for_heaven(a).day_stem_to_heaven.stage, LifeStage.DEATH)
        self.assertEqual(phases.for_heaven(c).day_branch_to_heaven.stage, LifeStage.DEATH)
        self.assertEqual(result.death_qi.position.branch, "辰")
        self.assertEqual(result.project((a, c)), ((), ()))

    def test_p132_yihai_forward_correction(self):
        chart = build_chart_structure("乙", "亥", make_plate("丑", "亥"))
        result = build_month_qi(chart, month_branch="子")
        a = chart.lessons[0].lesson.upper_branch
        self.assertEqual(a, "午")
        self.assertEqual(build_lifecycle(chart).for_heaven(a).day_stem_to_heaven.stage, LifeStage.DEATH)
        self.assertNotEqual(a, result.death_qi.position.branch)
        self.assertEqual(result.death_qi.position.branch, "辰")

    def test_month_boundary_scenarios_keep_separate_qi(self):
        clock = resolve_chart_time(datetime(2026, 2, 4, 4, 2), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        scenarios = calendar_marker_scenarios("甲", "子", "辰", resolve_solar_months(clock))
        result = tuple(month_qi_for_scenario(row) for row in scenarios)
        self.assertEqual([(row.month_branch, row.life_qi.position.branch,
                           row.death_qi.position.branch) for row in result],
                         [("丑", "亥", "巳"), ("寅", "子", "午")])

    def test_position_and_lifecycle_separation_8640(self):
        counts = Counter()
        for day, offset in product(range(60), range(12)):
            chart = build_chart_structure(STEMS[day % 10], BRANCHES[day % 12],
                                          make_plate(BRANCHES[offset], "子"))
            a, c = chart.lessons[0].lesson.upper_branch, chart.lessons[2].lesson.upper_branch
            phases = build_lifecycle(chart)
            dual_lifecycle = (phases.for_heaven(a).day_stem_to_heaven.stage is LifeStage.DEATH
                              and phases.for_heaven(c).day_branch_to_heaven.stage is LifeStage.DEATH)
            for month in BRANCHES:
                result = build_month_qi(chart, month_branch=month)
                death = result.death_qi.position.branch
                counts[dual_lifecycle, a == death and c == death] += 1
                for item in result.markers:
                    self.assertEqual(item.position.earth_palace,
                                     BRANCHES[(BRANCHES.index(item.position.branch)-offset) % 12])
                    self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
                self.assertEqual(result.project((death, a, death))[0],
                                 result.project((death, a, death))[2])
        self.assertEqual(counts, {(False, False): 8428, (True, False): 152,
                                  (False, True): 56, (True, True): 4})
