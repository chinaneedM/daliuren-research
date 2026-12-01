"""Frozen witnesses and exhaustive position checks for the lifecycle rules."""

import unittest
from collections import Counter
from itertools import product

from daliuren.foundation import BRANCHES, make_plate
from daliuren.lifecycle import BladeRule, LifeStage, build_lifecycle, life_stage_at
from daliuren.structure import build_chart_structure
from daliuren.transmissions import analyze_transmissions

STAGES = "长生 沐浴 冠带 临官 帝旺 衰 病 死 墓 绝 胎 养".split()
BRANCH_ORDER = {
    "wood": "亥子丑寅卯辰巳午未申酉戌",
    "fire": "寅卯辰巳午未申酉戌亥子丑",
    "earth": "申酉戌亥子丑寅卯辰巳午未",
    "metal": "巳午未申酉戌亥子丑寅卯辰",
    "water": "申酉戌亥子丑寅卯辰巳午未",
}
STEMS = "甲乙丙丁戊己庚辛壬癸"
ELEMENT_ORDER = ("wood", "fire", "earth", "metal", "water")
BRANCH_ELEMENTS = tuple(ELEMENT_ORDER[x] for x in (4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4))


class LifeCycleTests(unittest.TestCase):
    def test_all_sixty_element_branch_stages(self):
        for element, branches in BRANCH_ORDER.items():
            for branch, expected in zip(branches, STAGES):
                item = life_stage_at(element, branch)
                self.assertEqual((item.reference_element, item.target_branch, item.stage),
                                 (element, branch, expected))

    def test_all_ten_stems_lu_wang_and_two_source_bound_blades(self):
        day_lu = "寅卯巳午巳午申酉亥子"
        day_wang = "卯卯午午子子酉酉子子"
        p9_blades = ("卯", None, "午", None, "午", None, "酉", None, "子", None)
        p102_blades = "卯辰午未午未酉戌子丑"
        for i, stem in enumerate(STEMS):
            chart = build_chart_structure(stem, BRANCHES[i], make_plate("寅", "子"))
            result = build_lifecycle(chart)
            self.assertIs(result.day_lu, chart.day_lu)
            self.assertEqual((result.day_lu.branch, result.day_wang.branch), (day_lu[i], day_wang[i]))
            self.assertEqual(result.is_wang_lu, stem in "乙丁辛癸")
            first, second = result.blade_candidates
            self.assertEqual((first.rule, second.rule),
                             (BladeRule.P9_YIN_WITHOUT_BLADE, BladeRule.P102_103_YIN_LODGING))
            self.assertEqual(first.position.branch if first.position else None, p9_blades[i])
            self.assertEqual(second.position, chart.project((p102_blades[i],))[0])

    def test_earth_fetus_candidate_preserves_both_base_stages(self):
        self.assertEqual(life_stage_at("earth", "午").stage, LifeStage.FETUS)
        self.assertEqual(life_stage_at("earth", "子").stage, LifeStage.PEAK)
        actual = [(element, branch) for element, branch in product(BRANCH_ORDER, BRANCHES)
                  if life_stage_at(element, branch).extra_earth_fetus_candidate]
        self.assertEqual(actual, [("earth", "子")])
        self.assertEqual(life_stage_at("metal", "卯").stage, LifeStage.FETUS)
        self.assertEqual(life_stage_at("metal", "酉").stage, LifeStage.PEAK)

    def test_c1_frozen_yichou_two_reference_directions(self):
        chart = build_chart_structure("乙", "丑", make_plate("亥", "戌"))
        result = build_lifecycle(chart)
        first, third = result.project(tuple(chart.lessons[i].lesson.upper_branch for i in (0, 2)))
        self.assertEqual((first.heaven_position.branch, third.heaven_position.branch), ("巳", "寅"))
        self.assertEqual(first.day_stem_to_heaven.stage, LifeStage.ILLNESS)
        self.assertEqual(third.day_branch_to_heaven.stage, LifeStage.ILLNESS)
        self.assertEqual((first.heaven_to_earth.stage, third.heaven_to_earth.stage),
                         (LifeStage.CROWN, LifeStage.CROWN))

    def test_c1_frozen_jisi_day_lu_is_independent_of_office(self):
        chart = build_chart_structure("己", "巳", make_plate("午", "未"))
        result = build_lifecycle(chart)
        first = result.for_heaven(chart.lessons[0].lesson.upper_branch)
        self.assertEqual((first.heaven_position.branch, first.heaven_position.earth_palace),
                         ("午", "未"))
        self.assertEqual((first.day_stem_to_heaven.stage, first.heaven_to_earth.stage),
                         (LifeStage.FETUS, LifeStage.DECLINE))
        self.assertEqual(result.day_lu, first.heaven_position)
        self.assertEqual(result.day_wang.branch, "子")
        self.assertFalse(result.is_wang_lu)
        self.assertIsNone(result.blade_candidates[0].position)
        self.assertEqual(result.blade_candidates[1].position.branch, "未")
        self.assertEqual(life_stage_at("earth", "亥").stage, LifeStage.OFFICE)

    def test_c3_frozen_bingxu_same_heaven_branch_distinct_references(self):
        result = build_lifecycle(build_chart_structure("丙", "戌", make_plate("申", "卯")))
        first, third = result.project(("戌", "卯"))
        self.assertEqual((first.day_stem_to_heaven.stage, first.day_branch_to_heaven.stage,
                          first.heaven_to_earth.stage), ("墓", "冠带", "绝"))
        self.assertEqual((third.day_stem_to_heaven.stage, third.day_branch_to_heaven.stage,
                          third.heaven_to_earth.stage), ("沐浴", "死", "养"))

    def test_p106_guiyou_positions_project_to_chuan_in_order(self):
        plate = make_plate("未", "子")
        chart = build_chart_structure("癸", "酉", plate)
        result = build_lifecycle(chart)
        first_lesson = result.for_heaven(chart.lessons[0].lesson.upper_branch)
        self.assertEqual((first_lesson.heaven_position.branch, first_lesson.heaven_position.earth_palace),
                         ("申", "丑"))
        self.assertEqual((first_lesson.day_stem_to_heaven.stage, first_lesson.heaven_to_earth.stage),
                         (LifeStage.GROWTH, LifeStage.TOMB))
        transmissions = analyze_transmissions("癸", "酉", plate)
        self.assertEqual(transmissions.selected, tuple("卯戌巳"))
        projected = result.project(transmissions.selected)
        self.assertEqual(tuple(item.heaven_to_earth.stage for item in projected), ("绝", "死", "墓"))
        self.assertIs(result.for_heaven("卯"), projected[0])
        self.assertIs(result.project(("申", "申"))[1], first_lesson)

    def test_720_plates_all_positions_and_independent_c1_counts(self):
        selected_stages = {"长生", "沐浴", "帝旺", "病", "死", "墓", "绝"}
        counts = Counter()
        yin_blade_hits = 0
        for day, offset in product(range(60), range(12)):
            stem_index, branch_index = day % 10, day % 12
            chart = build_chart_structure(STEMS[stem_index], BRANCHES[branch_index],
                                          make_plate(BRANCHES[offset], "子"))
            result = build_lifecycle(chart)
            for heaven_index, heaven in enumerate(BRANCHES):
                row = result.for_heaven(heaven)
                earth = BRANCHES[(heaven_index - offset) % 12]
                self.assertEqual(row.heaven_position.earth_palace, earth)
                for phase, element, branch in (
                    (row.day_stem_to_heaven, ELEMENT_ORDER[stem_index // 2], heaven),
                    (row.day_branch_to_heaven, BRANCH_ELEMENTS[branch_index], heaven),
                    (row.heaven_to_earth, BRANCH_ELEMENTS[heaven_index], earth),
                ):
                    self.assertEqual((phase.reference_element, phase.target_branch), (element, branch))
                    self.assertEqual(phase.stage, STAGES[BRANCH_ORDER[element].index(branch)])
            first = result.for_heaven(chart.lessons[0].lesson.upper_branch)
            stage = first.day_stem_to_heaven.stage
            correct = stage in selected_stages or first.heaven_position == result.day_lu
            mistaken = stage in selected_stages or stage == LifeStage.OFFICE
            counts[correct, mistaken] += 1
            if stem_index % 2:
                yin_blade_hits += first.heaven_position == result.blade_candidates[1].position
        self.assertEqual(counts, {(False, False): 234, (False, True): 36,
                                  (True, False): 6, (True, True): 444})
        self.assertEqual(yin_blade_hits, 30)

    def test_invalid_elements_stems_or_branch_symbols(self):
        with self.assertRaises(ValueError):
            life_stage_at("金", "申")
        with self.assertRaises(ValueError):
            life_stage_at("metal", "庚")
        result = build_lifecycle(build_chart_structure("甲", "子", make_plate("子", "子")))
        with self.assertRaises(ValueError):
            result.project(("甲",))
