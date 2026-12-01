"""Day stem du markers: source tables, textual gaps and position checks."""
import unittest
from collections import Counter
from itertools import product

from daliuren.du_markers import DuKind, DuRule, build_du_markers
from daliuren.foundation import BRANCHES, make_plate
from daliuren.structure import build_chart_structure

STEMS = "甲乙丙丁戊己庚辛壬癸"


class DuTests(unittest.TestCase):
    def test_primary_full_table_and_opposite(self):
        for i, stem in enumerate(STEMS):
            chart = build_chart_structure(stem, BRANCHES[i % 2], make_plate("子", "子"))
            result = build_du_markers(chart)
            self.assertEqual(result.primary.rule, DuRule.DAQUAN_CUNYAN)
            self.assertEqual(result.primary.youdu.kind, DuKind.YOUDU)
            self.assertEqual(result.primary.ludu.kind, DuKind.LUDU)
            self.assertEqual(result.primary.youdu.position.branch, "丑子寅巳申丑子寅巳申"[i])
            self.assertEqual(result.primary.ludu.position.branch, "未午申亥寅未午申亥寅"[i])
            self.assertEqual(result.primary.youdu.reference_day_stem, stem)
            self.assertEqual(result.primary.witness_ids, ("DLR-WIT-0561", "DLR-WIT-0562"))

    def test_alternative_literal_table_and_unresolved_yi(self):
        expected = ("丑", None, "亥", "辰", "申", "丑", "子", "亥", "辰", "申")
        for i, stem in enumerate(STEMS):
            chart = build_chart_structure(stem, BRANCHES[i % 2], make_plate("子", "子"))
            result = build_du_markers(chart)
            alt = result.alternative
            self.assertEqual(alt.rule, DuRule.CUIYU_DIGITAL_LITERAL)
            self.assertEqual(alt.witness_ids, ("DLR-WIT-0563",))
            if expected[i] is None:
                self.assertIsNone(alt.youdu)
                self.assertIsNone(alt.ludu)
                self.assertEqual(alt.markers, ())
                self.assertIn("乙", alt.note)
                self.assertEqual(result.primary.youdu.position.branch, "子")
            else:
                self.assertEqual(alt.youdu.position.branch, expected[i])
                self.assertEqual(alt.ludu.position.branch,
                                 BRANCHES[(BRANCHES.index(expected[i]) + 6) % 12])

    def test_ding_variant_ludu_and_youdou_do_not_mix(self):
        chart = build_chart_structure("丁", "亥", make_plate("寅", "子"))
        result = build_du_markers(chart)
        a, b = result.candidates
        self.assertEqual(a.youdu.position.branch, "巳")
        self.assertEqual(a.ludu.position.branch, "亥")
        self.assertEqual(b.youdu.position.branch, "辰")
        self.assertEqual(b.ludu.position.branch, "戌")
        self.assertEqual(a.project(("酉", "亥", "丑"))[1], (a.ludu,))
        self.assertEqual(b.project(("酉", "亥", "丑"))[1], ())
        self.assertEqual(a.ludu.position.earth_palace, "酉")

    def test_invalid_projection_and_repeat_slots(self):
        chart = build_chart_structure("甲", "子", make_plate("丑", "子"))
        result = build_du_markers(chart)
        p = result.primary.project(("丑", "子", "丑"))
        self.assertEqual(p[0], p[2])
        self.assertEqual(p[1], ())
        with self.assertRaises(ValueError):
            result.primary.for_heaven("甲")

    def test_all_sixty_days_and_twelve_offsets(self):
        counts = Counter()
        for day, offset in product(range(60), range(12)):
            stem, branch = STEMS[day % 10], BRANCHES[day % 12]
            chart = build_chart_structure(stem, branch, make_plate(BRANCHES[offset], "子"))
            result = build_du_markers(chart)
            a, b = result.candidates
            for candidate in result.candidates:
                for item in candidate.markers:
                    self.assertEqual(item.position.earth_palace,
                                     BRANCHES[(BRANCHES.index(item.position.branch) - offset) % 12])
                    self.assertEqual(item.palace_labels.earth_branch, item.position.earth_palace)
            if b.youdu is None:
                counts["unknown"] += 1
            elif a.youdu.position == b.youdu.position:
                counts["same"] += 1
                self.assertEqual(a.ludu.position, b.ludu.position)
            else:
                counts["different"] += 1
                self.assertNotEqual(a.ludu.position, b.ludu.position)
        self.assertEqual(counts, {"unknown": 72, "same": 360, "different": 288})
