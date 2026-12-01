"""Month virtue, seasonal alternatives and source-bound position tests."""
import unittest
from collections import Counter
from datetime import datetime
from itertools import product

from daliuren.calendar_markers import calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.seasonal_markers import (
    Season, SeasonalKind, build_seasonal_markers, seasonal_for_scenario,
)
from daliuren.solar_months import resolve_solar_months
from daliuren.structure import build_chart_structure

MONTHS = "寅卯辰巳午未申酉戌亥子丑"
STEMS = "甲乙丙丁戊己庚辛壬癸"


class SeasonalTests(unittest.TestCase):
    def test_all_months_and_distinct_stem_lodging(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        for i, m in enumerate(MONTHS):
            r = build_seasonal_markers(chart, month_branch=m)
            self.assertEqual(r.month_virtue.intrinsic_stem, ("丙甲壬庚" * 3)[i])
            self.assertEqual(r.month_virtue.position.branch, ("巳寅亥申" * 3)[i])
            self.assertEqual(r.season, tuple(Season)[i // 3])
            self.assertEqual(r.heaven_joy.position.branch, "戌丑辰未"[i // 3])
            self.assertEqual(r.travel_guide.position.branch, "丑子亥戌"[i // 3])
            self.assertEqual(r.travel_daquan.position.branch, "丑子戌亥"[i // 3])
            self.assertEqual(len(r.recorded_variants), int(i % 4 == 0))
            if r.recorded_variants:
                self.assertEqual(r.recorded_variants[0].recorded_symbol, "己")

    def test_missing_and_explicit_season(self):
        chart = build_chart_structure("甲", "子", make_plate("午", "辰"))
        r = build_seasonal_markers(chart)
        self.assertIsNone(r.month_virtue)
        self.assertIsNone(r.heaven_joy)
        self.assertIsNone(r.travel_guide)
        self.assertIsNone(r.season)
        self.assertEqual(r.markers(travel_rule=SeasonalKind.TRAVEL_GUIDE), ())
        r = build_seasonal_markers(chart, season=Season.AUTUMN)
        self.assertIsNone(r.month_virtue)
        self.assertEqual(r.heaven_joy.position.branch, "辰")
        self.assertEqual(r.travel_guide.position.branch, "亥")
        self.assertEqual(r.travel_daquan.position.branch, "戌")
        for kwargs in ({"month_branch": "甲"}, {"season": "秋"},
                       {"month_branch": "寅", "season": Season.AUTUMN}):
            with self.assertRaises(ValueError):
                build_seasonal_markers(chart, **kwargs)

    def test_p138_month_input_difference_not_silent_correction(self):
        chart = build_chart_structure("庚", "戌", make_plate("辰", "未"))
        solar = build_seasonal_markers(chart, month_branch="酉")
        lunar_number_candidate = build_seasonal_markers(chart, month_branch="戌")
        self.assertEqual((solar.month_virtue.intrinsic_stem, solar.month_virtue.position.branch),
                         ("庚", "申"))
        self.assertEqual((lunar_number_candidate.month_virtue.intrinsic_stem,
                          lunar_number_candidate.month_virtue.position.branch), ("丙", "巳"))
        self.assertEqual(lunar_number_candidate.month_virtue.position.earth_palace, "申")
        self.assertEqual(solar.season, lunar_number_candidate.season)

    def test_travel_variants_are_alternative_projections(self):
        chart = build_chart_structure("辛", "未", make_plate("辰", "午"))
        r = build_seasonal_markers(chart, month_branch="酉")
        guide = SeasonalKind.TRAVEL_GUIDE
        daquan = SeasonalKind.TRAVEL_DAQUAN
        self.assertIn(r.travel_guide, r.for_heaven("亥", travel_rule=guide))
        self.assertNotIn(r.travel_guide, r.markers(travel_rule=daquan))
        self.assertIn(r.travel_daquan, r.for_heaven("戌", travel_rule=daquan))
        self.assertEqual(r.project(("亥", "戌", "亥"), travel_rule=guide)[0],
                         r.project(("亥", "戌", "亥"), travel_rule=guide)[2])
        with self.assertRaises(ValueError):
            r.markers(travel_rule=SeasonalKind.MONTH_VIRTUE)

    def test_solar_season_boundary(self):
        clock = resolve_chart_time(datetime(2026, 2, 4, 4, 2), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        scenarios = calendar_marker_scenarios("甲", "子", "辰", resolve_solar_months(clock))
        r = tuple(seasonal_for_scenario(x) for x in scenarios)
        self.assertEqual([(x.month_branch, x.season, x.heaven_joy.position.branch,
                           x.travel_guide.position.branch) for x in r],
                         [("丑", Season.WINTER, "未", "戌"), ("寅", Season.SPRING, "戌", "丑")])

    def test_finite_8640_and_48_season_offset_reference(self):
        counts = Counter()
        for day, d, m in product(range(60), range(12), MONTHS):
            chart = build_chart_structure(STEMS[day % 10], BRANCHES[day % 12],
                                          make_plate(BRANCHES[d], "子"))
            r = build_seasonal_markers(chart, month_branch=m)
            for rule in (SeasonalKind.TRAVEL_GUIDE, SeasonalKind.TRAVEL_DAQUAN):
                for item in r.markers(travel_rule=rule):
                    self.assertEqual(item.position.earth_palace,
                        BRANCHES[(BRANCHES.index(item.position.branch)-d) % 12])
                    self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
            counts[r.travel_guide.position == r.travel_daquan.position] += 1
        self.assertEqual(counts, {True: 4320, False: 4320})
        categories = Counter()
        for season, d in product(Season, range(12)):
            chart = build_chart_structure("甲", "子", make_plate(BRANCHES[d], "子"))
            r = build_seasonal_markers(chart, season=season)
            a = BRANCHES.index(r.travel_guide.position.earth_palace) % 3
            b = BRANCHES.index(r.travel_daquan.position.earth_palace) % 3
            categories[a, b] += 1
        self.assertEqual(categories, {(a,b): 8 if a == b else 4 for a,b in product(range(3), repeat=2)})
