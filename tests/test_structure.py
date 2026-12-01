"""Branch tables, source-bounded examples, and exhaustive plate coordinates."""

import unittest
from collections import Counter
from itertools import permutations, product

from daliuren.foundation import BRANCHES, Plate, make_plate
from daliuren.structure import (
    RULESET, PairRelation, PlateSide, branch_relations, build_chart_structure,
    find_branch_groups,
)
from daliuren.transmissions import analyze_transmissions


class StructureTests(unittest.TestCase):
    def test_all_144_ordered_pairs_against_printed_tables(self):
        pairs = {
            PairRelation.HARMONY: "子丑 寅亥 卯戌 辰酉 巳申 午未".split(),
            PairRelation.CLASH: "子午 丑未 寅申 卯酉 辰戌 巳亥".split(),
            PairRelation.HARM: "子未 丑午 寅巳 卯辰 申亥 酉戌".split(),
            PairRelation.BREAK: "子酉 丑辰 寅亥 卯午 巳申 戌未".split(),
        }
        directed = set("子卯 卯子 寅巳 巳申 申寅 丑戌 戌未 未丑 辰辰 午午 酉酉 亥亥".split())
        counts = Counter()
        for left, right in product(BRANCHES, repeat=2):
            actual = branch_relations(left, right)
            self.assertEqual(set(actual.symmetric), {
                relation for relation, values in pairs.items()
                if left + right in values or right + left in values
            })
            self.assertEqual({"".join(arrow) for arrow in actual.punishment_arrows},
                             {left + right, right + left} & directed)
            self.assertEqual(len(actual.punishment_arrows), len(set(actual.punishment_arrows)))
            counts.update(actual.symmetric)
        self.assertEqual(counts, {relation: 12 for relation in PairRelation})

    def test_relation_overlap_and_directed_punishment(self):
        self.assertEqual(branch_relations("寅", "亥").symmetric,
                         (PairRelation.HARMONY, PairRelation.BREAK))
        sn, ns = branch_relations("巳", "申"), branch_relations("申", "巳")
        self.assertEqual(sn, ns)
        self.assertEqual(sn.symmetric, (PairRelation.HARMONY, PairRelation.BREAK))
        self.assertEqual(sn.punishment_arrows, (("巳", "申"),))
        self.assertEqual(branch_relations("申", "寅").punishment_arrows, (("申", "寅"),))
        self.assertEqual(branch_relations("申", "寅").symmetric, (PairRelation.CLASH,))
        self.assertEqual(branch_relations("辰", "辰").punishment_arrows, (("辰", "辰"),))
        self.assertEqual(branch_relations("辰", "午").punishment_arrows, ())

    def test_complete_groups_keep_the_center_and_distinguish_the_four_earth_branches(self):
        for members, center, element in (
            ("申子辰", "子", "water"), ("亥卯未", "卯", "wood"),
            ("寅午戌", "午", "fire"), ("巳酉丑", "酉", "metal"),
        ):
            for order in permutations(members):
                group, = find_branch_groups(order).three_harmonies
                self.assertEqual(group.members, tuple(members))
                self.assertEqual((group.center, group.element), (center, element))
            self.assertFalse(find_branch_groups(members[0] * 2 + members[2]).three_harmonies)
        four_earth = find_branch_groups("辰戌丑未")
        self.assertTrue(four_earth.four_earth_branches_present)
        self.assertFalse(four_earth.three_harmonies)
        self.assertEqual(four_earth.three_punishments, (tuple("丑戌未"),))

    def test_p98_ren_shen_keeps_vertical_and_horizontal_references(self):
        plate = make_plate("卯", "子")
        chart = build_chart_structure("壬", "申", plate)
        self.assertEqual(chart.ruleset, RULESET)
        self.assertEqual(chart.lodging_to_day_earth.relations.symmetric, (PairRelation.HARM,))
        self.assertEqual(chart.first_to_third_heaven.relations.symmetric,
                         (PairRelation.HARMONY, PairRelation.BREAK))
        first = chart.lessons[0]
        self.assertEqual(first.lesson.lower_display, "壬")
        pair = first.earth_to_heaven
        self.assertEqual((pair.left.side, pair.left.branch, pair.left.earth_palace),
                         (PlateSide.EARTH, "亥", "亥"))
        self.assertEqual((pair.right.side, pair.right.branch, pair.right.earth_palace),
                         (PlateSide.HEAVEN, "寅", "亥"))
        self.assertTrue(pair.same_palace)
        self.assertFalse(pair.same_position)
        self.assertEqual(chart.day_lu, chart.project(("亥",))[0])
        self.assertEqual(chart.day_lu.earth_palace, "申")
        self.assertFalse(chart.third_heaven_to_lodging.same_palace)
        self.assertEqual(chart.third_heaven_to_lodging.left.branch,
                         chart.third_heaven_to_lodging.right.branch)

    def test_cross_pairs_keep_both_harmonies_and_same_site(self):
        plate = make_plate("寅", "子")
        chart = build_chart_structure("辛", "丑", plate)
        self.assertEqual(chart.first_heaven_to_day_earth.relations.symmetric, (PairRelation.HARMONY,))
        self.assertEqual(chart.third_heaven_to_lodging.relations.symmetric, (PairRelation.HARMONY,))
        self.assertFalse(chart.first_to_third_heaven.relations.symmetric)
        self.assertEqual((chart.day_lu.branch, chart.day_lu.earth_palace), ("酉", "未"))

        plate = make_plate("子", "子")
        chart = build_chart_structure("丁", "未", plate)
        self.assertTrue(chart.first_to_third_heaven.same_position)
        self.assertTrue(chart.lodging_to_day_earth.same_position)
        self.assertTrue(chart.lessons[0].earth_to_heaven.same_palace)
        self.assertFalse(chart.lessons[0].earth_to_heaven.same_position)

    def test_self_punishing_members_depend_on_the_explicit_lesson_scope(self):
        all_upper = build_chart_structure("甲", "辰", make_plate("未", "子"))
        self.assertEqual(all_upper.lesson_upper_groups.self_punishing_branches_present, set("辰午酉亥"))
        wide_only = build_chart_structure("壬", "午", make_plate("巳", "子"))
        self.assertEqual(wide_only.lesson_upper_groups.self_punishing_branches_present, set("辰酉亥"))
        self.assertEqual(wide_only.lesson_printed_branch_groups.self_punishing_branches_present,
                         set("辰午酉亥"))
        pair = wide_only.first_to_third_heaven
        self.assertEqual((pair.left.branch, pair.right.branch), ("辰", "亥"))
        self.assertFalse(pair.relations.punishment_arrows)

    def test_triple_membership_preserves_actual_transmission_order(self):
        for month_general, expected in (("卯", "未戌丑"), ("酉", "丑戌未")):
            plate = make_plate(month_general, "子")
            chart = build_chart_structure("乙", "丑", plate)
            result = analyze_transmissions("乙", "丑", plate)
            self.assertEqual(result.selected, tuple(expected))
            projected = chart.project(result.selected)
            self.assertEqual(tuple(site.branch for site in projected), tuple(expected))
            self.assertEqual(find_branch_groups(site.branch for site in projected).three_punishments,
                             (tuple("丑戌未"),))

    def test_unresolved_projections_retain_positions_and_repetitions(self):
        plate = make_plate("午", "子")
        chart = build_chart_structure("戊", "辰", plate)
        result = analyze_transmissions("戊", "辰", plate)
        self.assertIsNone(result.selected)
        self.assertEqual(len(result.conditional_projections), 2)
        for projection in result.conditional_projections:
            first, middle, last = chart.project(projection)
            self.assertEqual((first.branch, middle.branch, last.branch), projection)
            self.assertEqual(first, last)
            self.assertNotEqual(first, middle)

    def test_all_720_chart_offsets_and_day_lu_coordinates(self):
        stems = "甲乙丙丁戊己庚辛壬癸"
        lodgings = "寅辰巳未巳未申戌亥丑"
        day_lu = "寅卯巳午巳午申酉亥子"
        clashes, cross_harmonies, shared = 0, 0, 0
        all_self_upper, all_self_printed = 0, 0
        for day_index, offset in product(range(60), range(12)):
            day_stem, day_branch = stems[day_index % 10], BRANCHES[day_index % 12]
            chart = build_chart_structure(day_stem, day_branch, make_plate(BRANCHES[offset], "子"))
            expected_lu = day_lu[day_index % 10]
            self.assertEqual(chart.day_lu.branch, expected_lu)
            self.assertEqual(chart.day_lu.earth_palace, BRANCHES[(BRANCHES.index(expected_lu) - offset) % 12])
            first_earth, third_earth = lodgings[day_index % 10], day_branch
            first_index, third_index = BRANCHES.index(first_earth), BRANCHES.index(third_earth)
            for number, first_step in enumerate((first_index, first_index + offset,
                                                  third_index, third_index + offset), 1):
                item = chart.lessons[number - 1]
                pair = item.earth_to_heaven
                self.assertEqual(item.lesson.number, number)
                self.assertEqual(pair.left.branch, BRANCHES[first_step % 12])
                self.assertEqual(pair.right.branch, BRANCHES[(first_step + offset) % 12])
                self.assertTrue(pair.same_palace)

            upper_clash = PairRelation.CLASH in chart.first_to_third_heaven.relations.symmetric
            lower_clash = PairRelation.CLASH in chart.lodging_to_day_earth.relations.symmetric
            self.assertEqual(upper_clash, lower_clash)
            clashes += upper_clash
            left_cross = PairRelation.HARMONY in chart.first_heaven_to_day_earth.relations.symmetric
            right_cross = PairRelation.HARMONY in chart.third_heaven_to_lodging.relations.symmetric
            self.assertEqual(left_cross, right_cross)
            cross_harmonies += left_cross
            shared += chart.first_to_third_heaven.same_position
            all_self_upper += len(chart.lesson_upper_groups.self_punishing_branches_present) == 4
            all_self_printed += len(chart.lesson_printed_branch_groups.self_punishing_branches_present) == 4
        self.assertEqual((clashes, cross_harmonies, shared), (60, 60, 60))
        self.assertEqual((all_self_upper, all_self_printed), (2, 4))

    def test_invalid_symbols_ruleset_and_plates(self):
        with self.assertRaises(ValueError):
            branch_relations("甲", "戌")
        with self.assertRaises(ValueError):
            find_branch_groups(("子", "甲"))
        with self.assertRaises(ValueError):
            build_chart_structure("乙", "丑", Plate("子", "子", 1))
        with self.assertRaises(ValueError):
            build_chart_structure("乙", "子", make_plate("子", "子"))
        with self.assertRaises(ValueError):
            build_chart_structure("乙", "丑", make_plate("子", "子"), ruleset="UNREVIEWED")
