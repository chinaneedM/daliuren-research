"""Source witnesses and full day/offset checks for day and xun markers."""

import unittest
from collections import Counter
from itertools import product

from daliuren.foundation import BRANCHES, make_plate
from daliuren.generals import build_general_plate
from daliuren.shensha import MarkerKind, MarkerSource, build_shensha
from daliuren.structure import build_chart_structure
from daliuren.transmissions import analyze_transmissions

STEMS = "甲乙丙丁戊己庚辛壬癸"


class ShenshaTests(unittest.TestCase):
    def test_all_day_virtues_and_horses_with_their_input_roles(self):
        for day in range(60):
            stem, day_branch = STEMS[day % 10], BRANCHES[day % 12]
            chart = build_chart_structure(stem, day_branch, make_plate("子", "子"))
            result = build_shensha(chart)
            virtue, horse = result.day_virtue, result.day_horse
            self.assertEqual((virtue.kind, virtue.source, virtue.reference_symbol),
                             (MarkerKind.DAY_VIRTUE, MarkerSource.DAY_STEM, stem))
            self.assertEqual((horse.kind, horse.source, horse.reference_symbol),
                             (MarkerKind.DAY_HORSE, MarkerSource.DAY_BRANCH, day_branch))
            self.assertEqual(virtue.position.branch, "寅申巳亥巳寅申巳亥巳"[day % 10])
            self.assertEqual(horse.position.branch, ("寅亥申巳" * 3)[day % 12])

    def test_xun_aliases_are_metadata_on_the_same_markers(self):
        chart = build_chart_structure("丁", "亥", make_plate("戌", "巳"))
        result = build_shensha(chart)
        for marker, kind, stem, branch, aliases in (
            (result.xun_head, MarkerKind.XUN_HEAD, "甲", "申", ("仪神",)),
            (result.xun_tail, MarkerKind.XUN_TAIL, "癸", "巳", ("闭口",)),
            (result.xun_ding, MarkerKind.XUN_DING, "丁", "亥", ()),
        ):
            self.assertEqual((marker.kind, marker.source, marker.reference_symbol),
                             (kind, MarkerSource.XUN_DUN, stem))
            self.assertEqual((marker.position.branch, marker.source_aliases), (branch, aliases))
            self.assertEqual(marker.palace_labels.xun_dun_stem, stem)
            self.assertEqual(sum(row is marker for row in result.markers), 1)
        self.assertEqual(len(result.markers), 5)

    def test_c3_b03_day_horse_and_day_virtue_share_one_position(self):
        chart = build_chart_structure("辛", "未", make_plate("辰", "午"))
        result = build_shensha(chart)
        self.assertEqual(result.day_virtue.position, result.day_horse.position)
        self.assertEqual((result.day_horse.position.branch, result.day_horse.position.earth_palace),
                         ("巳", "未"))
        self.assertIs(result.day_virtue.palace_labels, result.day_horse.palace_labels)
        self.assertEqual(result.for_heaven("巳"), (result.day_virtue, result.day_horse))

    def test_p124_xinsi_horse_on_stem_lodging_with_white_tiger(self):
        plate = make_plate("辰", "卯")
        chart = build_chart_structure("辛", "巳", plate)
        result = build_shensha(chart)
        horse = result.day_horse
        self.assertEqual((horse.position.branch, horse.position.earth_palace), ("亥", "戌"))
        self.assertEqual(chart.lessons[0].earth_to_heaven.right, horse.position)
        generals = build_general_plate("辛", "巳", plate)
        self.assertEqual(generals.for_heaven(horse.position.branch).display_name, "白虎")
        transmissions = analyze_transmissions("辛", "巳", plate)
        self.assertEqual(transmissions.selected, ("午", "未", "申"))
        self.assertTrue(all(horse not in slot for slot in result.project(transmissions.selected)))

    def test_p125_wuchen_retains_virtue_void_and_unresolved_transmissions(self):
        plate = make_plate("戌", "辰")
        chart = build_chart_structure("戊", "辰", plate)
        result = build_shensha(chart)
        virtue = result.day_virtue
        self.assertEqual((virtue.position.branch, virtue.position.earth_palace), ("巳", "亥"))
        self.assertIsNone(virtue.palace_labels.xun_void_source)
        self.assertEqual(virtue.palace_labels.landing_void_source, "亥")
        transmissions = analyze_transmissions("戊", "辰", plate)
        self.assertIsNone(transmissions.selected)
        self.assertIn(("巳", "亥", "巳"), transmissions.conditional_projections)
        first, middle, last = result.project(("巳", "亥", "巳"))
        self.assertIn(virtue, first)
        self.assertNotIn(virtue, middle)
        self.assertEqual(first, last)

    def test_p140_guihai_three_labels_one_palace_and_separate_xun_head(self):
        plate = make_plate("酉", "午")
        chart = build_chart_structure("癸", "亥", plate)
        result = build_shensha(chart)
        markers = result.for_heaven("巳")
        self.assertEqual([item.kind for item in markers],
                         [MarkerKind.DAY_VIRTUE, MarkerKind.DAY_HORSE, MarkerKind.XUN_DING])
        self.assertEqual({item.position.earth_palace for item in markers}, {"寅"})
        self.assertTrue(all(item.palace_labels is markers[0].palace_labels for item in markers))
        self.assertEqual(result.xun_head.position.branch, "寅")
        upper_branches = tuple(row.lesson.upper_branch for row in chart.lessons)
        self.assertIn(result.xun_head, result.project(upper_branches)[2])
        transmissions = analyze_transmissions("癸", "亥", plate)
        self.assertEqual(transmissions.selected, ("辰", "未", "戌"))
        self.assertTrue(all(result.xun_head not in slot
                            for slot in result.project(transmissions.selected)))

    def test_wuzi_stems_cannot_supply_xun_markers(self):
        chart = build_chart_structure("戊", "辰", make_plate("戌", "辰"))
        result = build_shensha(chart)
        self.assertEqual(result.day_virtue.palace_labels.wuzi_yuandun_stem, "丁")
        self.assertEqual(result.xun_ding.position.branch, "卯")
        self.assertNotIn(result.xun_ding, result.for_heaven("巳"))
        self.assertEqual(result.xun_tail.position.branch, "酉")
        self.assertNotIn(result.xun_tail, result.for_heaven("亥"))

    def test_720_plates_reproduce_archived_overlap_and_void_counts(self):
        counts = Counter()
        for day, offset in product(range(60), range(12)):
            chart = build_chart_structure(STEMS[day % 10], BRANCHES[day % 12],
                                          make_plate(BRANCHES[offset], "子"))
            result = build_shensha(chart)
            day_virtue, day_horse = result.day_virtue, result.day_horse
            xun = day // 10
            self.assertEqual(result.xun_head.position.branch, "子戌申午辰寅"[xun])
            self.assertEqual(result.xun_tail.position.branch, "酉未巳卯丑亥"[xun])
            self.assertEqual(result.xun_ding.position.branch, "卯丑亥酉未巳"[xun])
            for item in result.markers:
                index = BRANCHES.index(item.position.branch)
                expected_palace = BRANCHES[(index - offset) % 12]
                self.assertEqual(item.position.earth_palace, expected_palace)
                self.assertEqual(item.palace_labels.earth_branch, expected_palace)
            same = day_virtue.position == day_horse.position
            virtue_void = bool(day_virtue.palace_labels.void_sources)
            horse_void = bool(day_horse.palace_labels.void_sources)
            counts["same"] += same
            counts["virtue_void"] += virtue_void
            counts["horse_void"] += horse_void
            counts["both_void"] += virtue_void and horse_void
            counts["same_void"] += same and virtue_void and horse_void
        self.assertEqual(counts, {"same": 180, "virtue_void": 220, "horse_void": 240,
                                  "both_void": 86, "same_void": 50})

    def test_invalid_heaven_branch_is_rejected(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        result = build_shensha(chart)
        with self.assertRaises(ValueError):
            result.project(("甲",))
