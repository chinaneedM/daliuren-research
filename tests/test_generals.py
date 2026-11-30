"""Frozen p32–35 witnesses and exhaustive selected-hour configurations."""
import unittest
from collections import Counter

from daliuren.foundation import BRANCHES, Plate, make_plate, build_four_lessons
from daliuren.transmissions import analyze_transmissions
from daliuren.generals import build_general_plate, relative_to_day_stem

STEMS = "甲乙丙丁戊己庚辛壬癸"
NAMES = "贵人 腾蛇 朱雀 六合 勾陈 青龙 天空 白虎 太常 玄武 太阴 天后".split()


class GeneralTests(unittest.TestCase):
    def test_p34_p35_dinghai(self):
        p = make_plate("戌", "巳")
        g = build_general_plate("丁", "亥", p)
        self.assertEqual((g.day_night, g.noble_heaven_branch,
                          g.noble_earth_palace, g.direction), ("DAY", "亥", "午", -1))
        self.assertEqual([x.display_name for x in g.palaces],
                         "天空 青龙 勾陈 六合 朱雀 腾蛇 贵人 天后 太阴 玄武 太常 白虎".split())
        u = tuple(x.upper_branch for x in build_four_lessons("丁", "亥", p))
        t = analyze_transmissions("丁", "亥", p).selected
        self.assertEqual(t, ("巳", "戌", "卯"))
        self.assertEqual([(x.display_name, x.relative) for x in g.project(u)],
                         [("天后", "官鬼"), ("天空", "兄弟"), ("白虎", "子孙"), ("朱雀", "妻财")])
        self.assertEqual([(x.display_name, x.relative) for x in g.project(t)],
                         [("天空", "兄弟"), ("腾蛇", "子孙"), ("太常", "父母")])
        self.assertIs(g.project(u)[1], g.project(t)[0])

    def test_p33_night_witness(self):
        g = build_general_plate("己", "丑", make_plate("亥", "子"))
        self.assertEqual((g.noble_heaven_branch, g.noble_earth_palace, g.direction),
                         ("申", "酉", -1))
        self.assertEqual(g.on_earth("寅").heaven_branch, "丑")
        self.assertEqual(g.on_earth("寅").display_name, "白虎")

    def test_all_ten_stem_nobles_and_hour_boundaries(self):
        for i, stem in enumerate(STEMS):
            for hour in BRANCHES:
                g = build_general_plate(stem, BRANCHES[i], make_plate(hour, hour))
                expected = ("丑子亥亥丑子丑午巳巳" if hour in "卯辰巳午未申"
                            else "未申酉酉未申未寅卯卯")[i]
                self.assertEqual(g.noble_heaven_branch, expected)

    def test_full_8640_selected_hour_domain(self):
        directions = Counter()
        wrong_coordinate = 0
        for d in range(60):
            stem, branch = STEMS[d % 10], BRANCHES[d % 12]
            for hour_i, hour in enumerate(BRANCHES):
                for offset in range(12):
                    p = make_plate(BRANCHES[(hour_i + offset) % 12], hour)
                    g = build_general_plate(stem, branch, p)
                    directions[g.direction] += 1
                    wrong_coordinate += (g.direction != (1 if g.noble_heaven_branch in "亥子丑寅卯辰" else -1))
                    self.assertEqual({x.display_name for x in g.palaces}, set(NAMES))
                    self.assertEqual(len({x.general_id for x in g.palaces}), 12)
                    # Independent traversal from fixed Earth noble palace.
                    start = BRANCHES.index(g.noble_earth_palace)
                    for i, name in enumerate(NAMES):
                        e = BRANCHES[(start + i * g.direction) % 12]
                        cell = g.on_earth(e)
                        self.assertEqual(cell.display_name, name)
                        self.assertEqual(cell.heaven_branch, p.heaven_on(e))
                        self.assertIs(cell, g.for_heaven(cell.heaven_branch))
        self.assertEqual(directions, {1: 4320, -1: 4320})
        self.assertEqual(wrong_coordinate, 4320)

    def test_all_120_relations_independent_table(self):
        # Elements in generating order; rows are reference, columns target.
        rel = ("兄弟", "子孙", "妻财", "官鬼", "父母")
        for i, stem in enumerate(STEMS):
            for j, branch in enumerate(BRANCHES):
                element = (4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4)[j]
                self.assertEqual(relative_to_day_stem(stem, branch), rel[(element - i//2) % 5])

    def test_day_night_pair_counts_and_repeated_projections(self):
        same = Counter()
        four = Counter()
        for d in range(60):
            stem, branch = STEMS[d % 10], BRANCHES[d % 12]
            for offset in range(12):
                a = build_general_plate(stem, branch, make_plate(BRANCHES[(3+offset)%12], "卯"))
                b = build_general_plate(stem, branch, make_plate(BRANCHES[offset], "子"))
                matches = [x for x in BRANCHES if a.for_heaven(x).general_id == b.for_heaven(x).general_id]
                same[len(matches)] += 1
                u = tuple(x.upper_branch for x in build_four_lessons(stem, branch, a.plate))
                four[sum(x in matches for x in u)] += 1
                self.assertEqual([x.relative for x in a.project(u)], [x.relative for x in b.project(u)])
                self.assertEqual(len(a.project(("子", "子"))), 2)
        self.assertEqual(same, {0: 264, 2: 456})
        self.assertEqual(four, {0: 496, 1: 128, 2: 96})

    def test_invalid_input_rejected(self):
        p = make_plate("子", "子")
        for stem, branch, plate in (("甲", "丑", p), ("假", "子", p),
                                    ("甲", "子", Plate("子", "子", 1))):
            with self.assertRaises(ValueError):
                build_general_plate(stem, branch, plate)
        with self.assertRaises(ValueError):
            build_general_plate("甲", "子", p, ruleset="UNKNOWN")
        with self.assertRaises(ValueError):
            relative_to_day_stem("甲", "贵人")
