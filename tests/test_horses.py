"""Horse lookup, input roles, boundary alternatives and archived examples."""
import unittest
from collections import Counter
from datetime import datetime
from itertools import product

from daliuren.calendar_markers import calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.horses import HorseKind, HorseRule, HorseSource, build_horses, horses_for_scenario
from daliuren.shensha import build_shensha
from daliuren.solar_months import resolve_solar_months
from daliuren.structure import build_chart_structure
from daliuren.transmissions import analyze_transmissions

MONTHS = "寅卯辰巳午未申酉戌亥子丑"
HORSES = "寅亥申巳" * 3


class HorseTests(unittest.TestCase):
    def test_all_months_tianma_and_month_horse(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        same = []
        for m, horse, tianma in zip(MONTHS, "申巳寅亥申巳寅亥申巳寅亥", "午申戌子寅辰午申戌子寅辰"):
            result = build_horses(chart, month_branch=m)
            self.assertEqual((result.month_horse.position.branch, result.tianma.position.branch),
                             (horse, tianma))
            self.assertEqual(result.month_horse.source, result.tianma.source)
            self.assertNotEqual(result.month_horse.rule, result.tianma.rule)
            self.assertIsNone(result.tianma.harmony_members)
            if result.month_horse.position == result.tianma.position:
                same.append(m)
        self.assertEqual(same, ["子"])

    def test_missing_inputs_are_not_natal_or_month_general(self):
        chart = build_chart_structure("辛", "巳", make_plate("辰", "卯"))
        result = build_horses(chart)
        self.assertIsNone(result.year_horse)
        self.assertIsNone(result.month_horse)
        self.assertIsNone(result.tianma)
        self.assertEqual(result.markers, (result.day_horse,))
        self.assertEqual(result.day_horse.position, build_shensha(chart).day_horse.position)
        self.assertEqual(result.day_horse.palace_labels, build_shensha(chart).day_horse.palace_labels)
        for kwargs in ({"current_year_branch": "甲"}, {"month_branch": "乙"}):
            with self.assertRaises(ValueError):
                build_horses(chart, **kwargs)
        with self.assertRaises(ValueError):
            result.for_heaven("甲")

    def test_p202_three_branch_horses_share_one_position(self):
        chart = build_chart_structure("丁", "酉", make_plate("子", "戌"))
        result = build_horses(chart, current_year_branch="巳", month_branch="丑")
        group = result.for_heaven("亥")
        self.assertEqual([item.kind for item in group], [HorseKind.YEAR, HorseKind.MONTH, HorseKind.DAY])
        self.assertEqual([item.reference_branch for item in group], ["巳", "丑", "酉"])
        self.assertEqual({item.source for item in group}, set(HorseSource))
        self.assertEqual({frozenset(item.harmony_members) for item in group}, {frozenset("巳酉丑")})
        self.assertTrue(all(item.palace_labels is group[0].palace_labels for item in group))
        self.assertEqual(group[0].position.earth_palace, "酉")
        self.assertEqual(result.tianma.position.branch, "辰")
        self.assertEqual(len(result.groups), 2)
        self.assertEqual(result.project(("亥", "辰", "亥"))[0], result.project(("亥", "辰", "亥"))[2])

    def test_p133_and_p134_two_horse_references(self):
        a = build_horses(build_chart_structure("乙", "未", make_plate("午", "巳")), month_branch="酉")
        self.assertEqual((a.day_horse.position.branch, a.tianma.position.branch), ("巳", "申"))
        b = build_horses(build_chart_structure("甲", "子", make_plate("亥", "巳")), month_branch="卯")
        self.assertEqual((b.day_horse.position.branch, b.tianma.position.branch), ("寅", "申"))
        self.assertEqual(b.day_horse.position.earth_palace, "申")

    def test_p264_day_horse_and_tianma_on_initial(self):
        chart = build_chart_structure("戊", "辰", make_plate("丑", "辰"))
        result = build_horses(chart, current_year_branch="巳", month_branch="子")
        self.assertEqual(result.day_horse.position, result.tianma.position)
        self.assertEqual(result.day_horse.position, result.month_horse.position)
        self.assertEqual(result.day_horse.position.earth_palace, "巳")
        self.assertEqual(result.year_horse.position.branch, "亥")
        self.assertEqual(analyze_transmissions("戊", "辰", chart.plate).selected, ("寅", "亥", "申"))
        self.assertEqual(result.project(("寅", "亥", "申"))[0],
                         (result.month_horse, result.day_horse, result.tianma))

    def test_month_boundary_candidates(self):
        clock = resolve_chart_time(datetime(2026, 2, 4, 4, 2), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        scenarios = calendar_marker_scenarios("甲", "子", "辰", resolve_solar_months(clock))
        results = tuple(horses_for_scenario(row) for row in scenarios)
        self.assertEqual([(r.month_branch, r.month_horse.position.branch, r.tianma.position.branch)
                          for r in results], [("丑", "亥", "辰"), ("寅", "申", "午")])
        self.assertTrue(all(r.year_horse is None for r in results))

    def test_all_branch_triples_and_plate_offsets(self):
        counts = Counter()
        for y, m, d, offset in product(range(12), repeat=4):
            chart = build_chart_structure("甲乙"[d % 2], BRANCHES[d],
                                          make_plate(BRANCHES[offset], "子"))
            result = build_horses(chart, current_year_branch=BRANCHES[y], month_branch=BRANCHES[m])
            branch_horses = (result.year_horse, result.month_horse, result.day_horse)
            self.assertEqual(tuple(item.position.branch for item in branch_horses),
                             tuple(HORSES[i] for i in (y, m, d)))
            counts[len({item.position.branch for item in branch_horses})] += 1
            for item in result.markers:
                self.assertEqual(item.position.earth_palace,
                                 BRANCHES[(BRANCHES.index(item.position.branch) - offset) % 12])
                self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
            self.assertEqual(sum(len(group.markers) for group in result.groups), 4)
        self.assertEqual(counts, {1: 1296, 2: 11664, 3: 7776})
