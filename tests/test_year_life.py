"""Frozen year-life witnesses and exhaustive sexagenary comparison checks."""

import unittest
from itertools import product

from daliuren.foundation import BRANCHES, make_plate
from daliuren.structure import PlateSide, build_chart_structure
from daliuren.transmissions import analyze_transmissions
from daliuren.year_life import AnnualDirection, AnnualRule, DistanceSource, YearPillar, resolve_year_life

MALE = AnnualDirection.MALE_FORWARD
FEMALE = AnnualDirection.FEMALE_REVERSE
STANDARD = AnnualRule.JINZHEN_STANDARD
XUN = AnnualRule.BIRTH_XUN_COMPARISON
STEMS = "甲乙丙丁戊己庚辛壬癸"
YEAR_PILLARS = tuple(YearPillar(*pair) for pair in zip(STEMS * 6, BRANCHES * 5))


def four_values(result):
    return {
        (item.direction, item.rule): (item.stem, None if item.position is None else item.position.branch)
        for item in result.annual_candidates
    }


class YearLifeTests(unittest.TestCase):
    def test_c3_b04_same_branch_for_both_methods_in_jiazi_xun(self):
        chart = build_chart_structure("甲", "午", make_plate("辰", "巳"))
        result = resolve_year_life(chart, birth_year=YearPillar("己", "巳"),
                                   current_year=YearPillar("辛", "丑"), elapsed_years=32)
        self.assertEqual((result.birth_xun, result.natal.branch, result.distance.nominal_age),
                         (0, "巳", 33))
        self.assertEqual(four_values(result),
                         {(MALE, STANDARD): ("戊", "戌"), (MALE, XUN): ("戊", "戌"),
                          (FEMALE, STANDARD): ("庚", "子"), (FEMALE, XUN): ("庚", "子")})
        for item in result.annual_candidates:
            if item.direction is FEMALE:
                position = item.position
                self.assertEqual((position.branch, position.upper.branch,
                                  position.heaven_occurrence.earth_palace), ("子", "亥", "丑"))

    def test_c3_t14_and_t15_distinct_candidates_and_lesson_coordinates(self):
        chart = build_chart_structure("庚", "辰", make_plate("午", "未"))
        result = resolve_year_life(chart, birth_year=YearPillar("丁", "亥"),
                                   current_year=YearPillar("壬", "子"), elapsed_years=25)
        self.assertEqual(result.birth_xun, 2)
        self.assertEqual(four_values(result),
                         {(MALE, STANDARD): ("辛", "卯"), (MALE, XUN): ("辛", "亥"),
                          (FEMALE, STANDARD): ("丁", "未"), (FEMALE, XUN): ("丁", "卯")})
        self.assertEqual((result.natal.branch, result.natal.upper.branch,
                          result.natal.heaven_occurrence.earth_palace), ("亥", "戌", "子"))
        female = {item.rule: item.position for item in result.annual_candidates
                  if item.direction is FEMALE}
        for rule, branch, upper, landing, own_lesson, upper_lesson in (
            (STANDARD, "未", "午", "申", 1, 2), (XUN, "卯", "寅", "辰", 3, 4),
        ):
            p = female[rule]
            self.assertEqual((p.branch, p.upper.branch, p.heaven_occurrence.earth_palace),
                             (branch, upper, landing))
            self.assertEqual((p.branch_in_lessons, p.upper_in_lessons),
                             ((own_lesson,), (upper_lesson,)))
            self.assertEqual(p.landing_palace_in_lesson_sources, (own_lesson,))
            self.assertEqual(p.upper.earth_palace, branch)
            self.assertIs(p.heaven_occurrence.side, PlateSide.HEAVEN)

    def test_p138_branch_shortcut_retains_unknown_stem(self):
        chart = build_chart_structure("庚", "戌", make_plate("辰", "未"))
        result = resolve_year_life(chart, birth_year=YearPillar("丙", "寅"),
                                   current_year_branch="未", direction=MALE)
        self.assertEqual(result.distance.source, DistanceSource.YEAR_BRANCHES_MOD_12)
        self.assertIsNone(result.distance.nominal_age)
        self.assertEqual(four_values(result), {(MALE, STANDARD): (None, "未"), (MALE, XUN): (None, "未")})
        annual = result.annual_candidates[0].position
        self.assertEqual((annual.branch, annual.upper.branch, annual.heaven_occurrence.earth_palace),
                         ("未", "辰", "戌"))
        self.assertEqual((annual.branch_in_lessons, annual.upper_in_lessons), ((3,), (4,)))
        self.assertEqual((result.natal.branch, result.natal.upper.branch,
                          result.natal.heaven_occurrence.earth_palace), ("寅", "亥", "巳"))
        transmissions = analyze_transmissions(chart.day_stem, chart.day_branch, chart.plate)
        self.assertEqual(transmissions.selected, ("巳", "寅", "亥"))
        matches = result.natal.match_transmissions(transmissions.selected)
        self.assertEqual((matches.branch_slots, matches.upper_slots), ((2,), (3,)))
        repeats = result.natal.match_transmissions(("寅", "亥", "寅"))
        self.assertEqual((repeats.branch_slots, repeats.upper_slots), ((1, 3), (2,)))

    def test_both_pillars_determine_cycle_remainder_but_only_exact_input_gives_age(self):
        chart = build_chart_structure("庚", "辰", make_plate("午", "未"))
        params = {"birth_year": YearPillar("丁", "亥"), "current_year": YearPillar("壬", "子")}
        cycle_only = resolve_year_life(chart, **params)
        exact = resolve_year_life(chart, **params, elapsed_years=85)
        self.assertEqual(cycle_only.distance.source, DistanceSource.YEAR_PILLARS_MOD_60)
        self.assertEqual(cycle_only.distance.value, 25)
        self.assertIsNone(cycle_only.distance.nominal_age)
        self.assertEqual(exact.distance.nominal_age, 86)
        self.assertEqual(four_values(cycle_only), four_values(exact))

        same_branch = resolve_year_life(chart, birth_year=YearPillar("甲", "子"),
                                        current_year=YearPillar("丙", "子"), elapsed_years=12)
        self.assertEqual(same_branch.distance.nominal_age, 13)
        self.assertEqual(four_values(same_branch)[MALE, STANDARD], ("戊", "寅"))

    def test_only_mod_12_or_missing_birth_xun_keeps_independent_unknown_fields(self):
        chart = build_chart_structure("庚", "辰", make_plate("午", "未"))
        shortcut = resolve_year_life(chart, natal_branch="亥", elapsed_mod_12=1, direction=FEMALE)
        self.assertEqual(shortcut.current_year_branch, "子")
        self.assertIsNone(shortcut.birth_xun)
        self.assertEqual(shortcut.distance.source, DistanceSource.SUPPLIED_MOD_12)
        self.assertEqual(four_values(shortcut), {(FEMALE, STANDARD): (None, "未"),
                                                (FEMALE, XUN): (None, None)})
        exact = resolve_year_life(chart, natal_branch="亥", elapsed_years=25, direction=FEMALE)
        self.assertEqual(four_values(exact), {(FEMALE, STANDARD): ("丁", "未"),
                                            (FEMALE, XUN): ("丁", None)})
        known_xun = resolve_year_life(chart, birth_year=YearPillar("丁", "亥"), elapsed_mod_12=1,
                                      direction=FEMALE)
        self.assertEqual(four_values(known_xun), {(FEMALE, STANDARD): (None, "未"),
                                                (FEMALE, XUN): (None, "卯")})

    def test_current_pillar_and_exact_distance_recover_birth_pillar(self):
        chart = build_chart_structure("庚", "辰", make_plate("午", "未"))
        exact = resolve_year_life(chart, current_year=YearPillar("壬", "子"), elapsed_years=25)
        partial = resolve_year_life(chart, current_year=YearPillar("壬", "子"), elapsed_mod_12=1)
        self.assertTrue(exact.birth_year_inferred)
        self.assertTrue(exact.natal_branch_inferred)
        self.assertTrue(partial.natal_branch_inferred)
        self.assertEqual((exact.birth_year, exact.birth_xun, exact.natal.branch),
                         (YearPillar("丁", "亥"), 2, "亥"))
        self.assertIsNone(partial.birth_year)
        self.assertIsNone(partial.birth_xun)
        self.assertEqual(partial.natal.branch, "亥")

    def test_unknown_inputs_do_not_select_an_annual_result(self):
        result = resolve_year_life(build_chart_structure("甲", "子", make_plate("子", "子")))
        self.assertIsNone(result.natal)
        self.assertIsNone(result.birth_xun)
        self.assertEqual(result.distance.source, DistanceSource.UNKNOWN)
        self.assertEqual(len(four_values(result)), 4)
        self.assertEqual(set(four_values(result).values()), {(None, None)})

    def test_equal_branch_symbols_across_positions_keep_each_role(self):
        chart = build_chart_structure("甲", "子", make_plate("午", "子"))
        natal = resolve_year_life(chart, natal_branch="子").natal
        self.assertEqual(natal.upper.branch, natal.heaven_occurrence.earth_palace)
        self.assertEqual(natal.upper.earth_palace, natal.heaven_occurrence.branch)
        self.assertNotEqual(natal.upper, natal.heaven_occurrence)

    def test_all_7200_year_distance_and_direction_combinations(self):
        chart = build_chart_structure("甲", "子", make_plate("午", "子"))
        agreements = 0
        for birth_index, elapsed in product(range(60), repeat=2):
            birth = YEAR_PILLARS[birth_index]
            xun = birth_index // 10
            current = YEAR_PILLARS[(birth_index + elapsed) % 60]
            result = resolve_year_life(chart, birth_year=birth, current_year=current)
            for direction, anchor_stem, step, zone in (
                (MALE, "丙", 1, "寅子戌申午辰"), (FEMALE, "壬", -1, "申午辰寅子戌"),
            ):
                matches = [row for row in result.annual_candidates if row.direction is direction]
                both = {}
                for row, anchor_branch in zip(matches, (zone[0], zone[xun])):
                    anchor = YEAR_PILLARS.index(YearPillar(anchor_stem, anchor_branch))
                    expected = YEAR_PILLARS[(anchor + elapsed * step) % 60]
                    self.assertEqual((row.stem, row.position.branch), (expected.stem, expected.branch))
                    both[row.rule] = row.position.branch
                agreements += both[STANDARD] == both[XUN]
        self.assertEqual(agreements, 1200)

    def test_inconsistent_and_invalid_inputs_are_rejected(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        with self.assertRaises(ValueError):
            YearPillar("甲", "丑")
        for params in (
            {"natal_branch": "己"},
            {"birth_year": YearPillar("丙", "寅"), "natal_branch": "卯"},
            {"current_year": YearPillar("壬", "子"), "current_year_branch": "午"},
            {"elapsed_years": -1}, {"elapsed_years": True}, {"elapsed_mod_12": 12},
            {"elapsed_years": 25, "elapsed_mod_12": 2},
            {"natal_branch": "子", "current_year_branch": "丑", "elapsed_years": 12},
            {"birth_year": YearPillar("甲", "子"), "current_year": YearPillar("戊", "子"),
             "elapsed_years": 12},
        ):
            with self.subTest(params=params), self.assertRaises(ValueError):
                resolve_year_life(chart, **params)
