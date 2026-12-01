"""Archived examples and exhaustive checks for stem and void labels."""

import unittest
from collections import Counter

from daliuren.dungan import RULESET, build_dungan_plate
from daliuren.foundation import BRANCHES, Plate, build_four_lessons, make_plate
from daliuren.generals import build_general_plate
from daliuren.transmissions import analyze_transmissions

STEMS = "甲乙丙丁戊己庚辛壬癸"
SIX_XUN = (("子", "酉", "戌亥"), ("戌", "未", "申酉"), ("申", "巳", "午未"),
           ("午", "卯", "辰巳"), ("辰", "丑", "寅卯"), ("寅", "亥", "子丑"))
RELATIVES = ("兄弟", "子孙", "妻财", "官鬼", "父母")


class DunganTests(unittest.TestCase):
    def test_p36_to_p38_dinghai_and_inconsistent_printed_values(self):
        plate = make_plate("戌", "巳")
        labels = build_dungan_plate("丁", "亥", plate)
        self.assertEqual(labels.ruleset, RULESET)
        self.assertEqual((labels.xun_head_branch, labels.xun_tail_branch), ("申", "巳"))
        self.assertEqual(labels.xun_void_branches, ("午", "未"))
        self.assertEqual([cell.xun_dun_stem for cell in labels.project(BRANCHES)],
                         [*"戊己庚辛壬癸", None, None, *"甲乙丙丁"])
        self.assertEqual("".join(cell.wuzi_yuandun_stem for cell in labels.project(BRANCHES)),
                         "庚辛壬癸甲乙丙丁戊己庚辛")
        lessons = build_four_lessons("丁", "亥", plate)
        four = labels.project(tuple(lesson.upper_branch for lesson in lessons))
        self.assertEqual("".join(cell.xun_dun_stem for cell in four), "戊癸壬乙")
        self.assertEqual("".join(cell.wuzi_yuandun_stem for cell in four), "庚乙甲己")
        # p37's local 辰壬/酉丁 labels differ from the complete printed table.
        self.assertIn("DLR-OPEN-0014", labels.issue_ids)
        result = analyze_transmissions("丁", "亥", plate)
        self.assertEqual(result.selected, tuple("巳戌卯"))
        three = labels.project(result.selected)
        self.assertEqual("".join(cell.xun_dun_stem for cell in three), "癸丙辛")
        self.assertEqual("".join(cell.wuzi_yuandun_stem for cell in three), "乙庚癸")
        self.assertEqual([(cell.branch_relative, cell.xun_dun_relative, cell.wuzi_dun_relative)
                          for cell in three],
                         [("兄弟", "官鬼", "父母"), ("子孙", "兄弟", "妻财"),
                          ("父母", "妻财", "官鬼")])
        self.assertIs(four[1], three[0])

    def test_p92_guisi_separate_heaven_and_earth_coordinates(self):
        labels = build_dungan_plate("癸", "巳", make_plate("亥", "申"))
        self.assertEqual(labels.xun_void_branches, tuple("午未"))
        self.assertEqual([(cell.heaven_branch, cell.landing_void_source)
                          for cell in labels.palaces if cell.is_landing_void],
                         [("酉", "午"), ("戌", "未")])
        self.assertIsNone(labels.for_heaven("午").xun_dun_stem)
        self.assertEqual(labels.for_heaven("酉").xun_dun_stem, "乙")

    def test_p93_dingchou_double_void_has_two_sources(self):
        plate = make_plate("午", "巳")
        labels = build_dungan_plate("丁", "丑", plate)
        result = analyze_transmissions("丁", "丑", plate)
        self.assertEqual(result.selected, tuple("申酉戌"))
        first, middle, last = labels.project(result.selected)
        self.assertEqual([(cell.xun_void_source, cell.landing_void_source)
                          for cell in (first, middle, last)],
                         [("申", None), ("酉", "申"), (None, "酉")])
        self.assertEqual(middle.void_sources, {"申", "酉"})
        self.assertEqual([cell.xun_dun_stem for cell in (first, middle, last)], [None, None, "甲"])
        self.assertEqual([cell.xun_dun_relative for cell in (first, middle, last)],
                         [None, None, "父母"])
        self.assertEqual([cell.wuzi_yuandun_stem for cell in (first, middle, last)],
                         list("戊己庚"))

    def test_p142_yiyou_preserves_both_methods_and_shared_source(self):
        plate = make_plate("戌", "巳")
        labels = build_dungan_plate("乙", "酉", plate)
        result = analyze_transmissions("乙", "酉", plate)
        self.assertEqual(result.selected, tuple("未子巳"))
        first, middle, last = labels.project(result.selected)
        self.assertEqual((first.xun_dun_stem, first.wuzi_yuandun_stem), (None, "癸"))
        self.assertEqual((first.xun_void_source, first.landing_void_source), ("未", None))
        self.assertEqual((middle.xun_void_source, middle.landing_void_source), (None, "未"))
        self.assertEqual(first.void_sources, middle.void_sources)
        self.assertEqual((last.xun_dun_relative, last.wuzi_dun_relative), ("父母", "官鬼"))
        self.assertIn("DLR-OPEN-0057", labels.issue_ids)

    def test_frozen_b01_and_b02_general_is_independent_of_void(self):
        plate = make_plate("午", "辰")
        labels = build_dungan_plate("乙", "丑", plate)
        general = build_general_plate("乙", "丑", plate)
        self.assertEqual(general.for_heaven("午").display_name, "天空")
        a, b = labels.project(("午", "卯"))
        self.assertEqual((a.branch_relative, a.xun_dun_stem, a.wuzi_yuandun_stem),
                         ("子孙", "庚", "壬"))
        self.assertEqual((b.branch_relative, b.xun_dun_stem, b.wuzi_yuandun_stem),
                         ("兄弟", "丁", "己"))
        self.assertFalse(a.void_sources or b.void_sources)

        plate = make_plate("申", "申")
        labels = build_dungan_plate("壬", "申", plate)
        result = analyze_transmissions("壬", "申", plate)
        self.assertEqual(result.selected, tuple("亥申寅"))
        first, middle, last = labels.project(result.selected)
        self.assertEqual((first.xun_void_source, first.landing_void_source), ("亥", "亥"))
        self.assertEqual(first.void_sources, {"亥"})
        self.assertFalse(middle.void_sources or last.void_sources)

    def test_unresolved_transmissions_can_project_each_retained_candidate(self):
        plate = make_plate("午", "子")
        labels = build_dungan_plate("戊", "辰", plate)
        result = analyze_transmissions("戊", "辰", plate)
        self.assertIsNone(result.selected)
        projected = [labels.project(candidate) for candidate in result.conditional_projections]
        self.assertEqual({tuple(cell.heaven_branch for cell in three) for three in projected},
                         {tuple("亥巳亥"), tuple("巳亥巳")})
        for three in projected:
            self.assertIs(three[0], three[2])

    def test_exhaustive_sexagenary_days_and_plate_offsets(self):
        counts = Counter()
        agreements = Counter()
        # Use each fixed 旬 table and the five 子-stem rows as independent references.
        for head, tail, voids in SIX_XUN:
            start = BRANCHES.index(head)
            cycle = (BRANCHES + BRANCHES)[start:start + 12]
            expected_xun = dict(zip(cycle, STEMS))
            for i, (day_stem, day_branch) in enumerate(zip(STEMS, cycle)):
                wuzi_start = STEMS.index("甲丙戊庚壬"[i % 5])
                expected_wuzi = dict(zip(BRANCHES, (STEMS * 3)[wuzi_start:wuzi_start + 12]))
                for month_general in BRANCHES:
                    plate = make_plate(month_general, "子")
                    labels = build_dungan_plate(day_stem, day_branch, plate)
                    self.assertEqual((labels.xun_head_branch, labels.xun_tail_branch), (head, tail))
                    self.assertEqual(labels.xun_void_branches, tuple(voids))
                    for earth, heaven in plate.pairs():
                        cell = labels.for_heaven(heaven)
                        self.assertIs(cell, labels.on_earth(earth))
                        self.assertEqual((cell.heaven_branch, cell.earth_branch), (heaven, earth))
                        self.assertEqual(cell.xun_dun_stem, expected_xun.get(heaven))
                        self.assertEqual(cell.wuzi_yuandun_stem, expected_wuzi[heaven])
                        self.assertEqual(cell.xun_void_source, heaven if heaven in voids else None)
                        self.assertEqual(cell.landing_void_source, earth if earth in voids else None)
                        self.assertEqual(cell.wuzi_dun_relative,
                                         RELATIVES[(STEMS.index(expected_wuzi[heaven])//2 - i//2) % 5])
                        if heaven in expected_xun:
                            self.assertEqual(cell.xun_dun_relative,
                                             RELATIVES[(STEMS.index(expected_xun[heaven])//2 - i//2) % 5])
                            agreements[cell.xun_dun_stem == cell.wuzi_yuandun_stem] += 1
                        else:
                            self.assertIsNone(cell.xun_dun_relative)
                        counts[cell.is_xun_void, cell.is_landing_void] += 1

        self.assertEqual(counts, {(True, False): 1200, (False, True): 1200,
                                  (True, True): 240, (False, False): 6000})
        self.assertEqual(agreements, {True: 1440, False: 5760})

    def test_input_validation(self):
        plate = make_plate("子", "子")
        for stem, branch in (("甲", "丑"), ("假", "子"), ("甲", "甲")):
            with self.assertRaises(ValueError):
                build_dungan_plate(stem, branch, plate)
        with self.assertRaises(ValueError):
            build_dungan_plate("甲", "子", plate, ruleset="UNREVIEWED")
        with self.assertRaises(ValueError):
            build_dungan_plate("甲", "子", Plate("子", "子", 1))
        labels = build_dungan_plate("甲", "子", plate)
        with self.assertRaises(ValueError):
            labels.project(("甲",))
