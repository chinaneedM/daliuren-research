"""Source-bound seasonal and palace strength calculations."""
import unittest
from collections import Counter
from datetime import datetime
from itertools import product

from daliuren.calendar_markers import calendar_marker_scenarios
from daliuren.chart_time import DayBoundary, resolve_chart_time
from daliuren.foundation import BRANCHES, make_plate
from daliuren.lifecycle import LifeStage, build_lifecycle
from daliuren.seasonal_markers import Season
from daliuren.solar_months import resolve_solar_months
from daliuren.strength import (
    ElementRelation, Strength, build_strength, element_relation, observe,
    seasonal_strength, strength_for_scenario,
)
from daliuren.structure import build_chart_structure

STEMS = "甲乙丙丁戊己庚辛壬癸"
MONTHS = "寅卯辰巳午未申酉戌亥子丑"
ELEMENTS = ("wood", "fire", "earth", "metal", "water")
STRONG = {Strength.WANG, Strength.XIANG}


class StrengthTests(unittest.TestCase):
    def test_five_element_table(self):
        rows = ("旺相死囚休", "休旺相死囚", "囚休旺相死", "死囚休旺相", "相死囚休旺")
        for e, row in zip(ELEMENTS, rows):
            self.assertEqual("".join(seasonal_strength(e, t).value for t in ELEMENTS), row)
        for e in ELEMENTS:
            self.assertEqual(len({seasonal_strength(e, t) for t in ELEMENTS}), 5)
        with self.assertRaises(ValueError):
            element_relation("x", "wood")

    def test_missing_inputs_and_season_only(self):
        chart = build_chart_structure("甲", "子", make_plate("辰", "子"))
        r = build_strength(chart)
        self.assertIsNone(r.primary.ruling_element)
        self.assertIsNone(r.sensitivity.ruling_element)
        self.assertTrue(all(p.main_season is None for p in r.positions))
        self.assertEqual(len(r.positions), 12)
        r = build_strength(chart, season=Season.SPRING)
        self.assertEqual(r.primary.for_symbol("甲"), Strength.WANG)
        self.assertIsNone(r.sensitivity.for_symbol("甲"))
        self.assertIsNone(r.sensitivity.ruling_element)
        for kwargs in ({"month_branch": "甲"}, {"season": "春"},
                       {"month_branch": "丑", "season": Season.SPRING}):
            with self.assertRaises(ValueError):
                build_strength(chart, **kwargs)
        with self.assertRaises(ValueError):
            r.primary.for_symbol("x")

    def test_profiles_and_return_elements(self):
        chart = build_chart_structure("甲", "子", make_plate("子", "子"))
        for i, m in enumerate(MONTHS):
            r = build_strength(chart, month_branch=m)
            self.assertEqual(r.primary.ruling_element, ("wood","fire","metal","water")[i//3])
            self.assertEqual(r.sensitivity.ruling_element,
                             "earth" if m in "辰未戌丑" else r.primary.ruling_element)
            self.assertTrue(r.sensitivity.is_sensitivity_hypothesis)
            self.assertFalse(r.primary.is_sensitivity_hypothesis)
            self.assertEqual(r.return_element, ("metal","water","wood","fire")[i//3])
            self.assertEqual(r.primary.for_element(r.return_element),
                             Strength.QIU if i < 6 else Strength.SI)

    def test_p106_guiyou_distinct_references(self):
        chart = build_chart_structure("癸", "酉", make_plate("未", "子"))
        r = build_strength(chart, month_branch="卯")
        p = r.for_heaven("申")
        self.assertEqual(p.position.earth_palace, "丑")
        self.assertEqual(p.day_stem_to_heaven.reference_symbol, "癸")
        self.assertEqual(p.day_stem_to_heaven.lifecycle.stage, LifeStage.GROWTH)
        self.assertEqual(p.heaven_to_earth.lifecycle.stage, LifeStage.TOMB)
        self.assertEqual(p.day_stem_to_heaven.relation, ElementRelation.TARGET_GENERATES_REFERENCE)
        self.assertEqual(p.earth_to_heaven.relation, ElementRelation.REFERENCE_GENERATES_TARGET)
        self.assertEqual(p.heaven_to_earth.relation, ElementRelation.TARGET_GENERATES_REFERENCE)
        self.assertEqual(r.lessons[0].upward.reference_symbol, "癸")
        self.assertEqual(r.lessons[0].downward.target_branch, "丑")
        self.assertEqual(r.for_heaven("卯").heaven_to_earth.lifecycle.stage, LifeStage.EXTINCTION)
        self.assertEqual(r.for_heaven("辰").heaven_to_earth.lifecycle.stage, LifeStage.BATH)
        self.assertEqual(r.for_heaven("卯").main_season, Strength.WANG)
        self.assertEqual(r.project(("申","卯","申"))[0], r.project(("申","卯","申"))[2])

    def test_general_carrier_not_intrinsic_general_element(self):
        chart = build_chart_structure("庚", "寅", make_plate("未", "子"))
        r = build_strength(chart, month_branch="卯")
        self.assertEqual(r.lessons[0].position.position.branch, "卯")
        self.assertEqual(r.lessons[0].position.main_season, Strength.WANG)
        self.assertEqual(r.primary.for_symbol("庚"), Strength.QIU)
        self.assertEqual(r.lessons[0].upward.lifecycle.stage, LifeStage.FETUS)
        self.assertFalse(r.lessons[0].upward.listed_phase)
        for p in r.positions:
            self.assertEqual(p.main_season, r.primary.for_symbol(p.position.branch))
            self.assertEqual(len(p.general_name), 2)

    def test_month_boundary(self):
        clock = resolve_chart_time(datetime(2026,2,4,4,2), "Asia/Shanghai", DayBoundary.MIDNIGHT)
        rows = calendar_marker_scenarios("甲","子","辰",resolve_solar_months(clock))
        result = tuple(strength_for_scenario(x) for x in rows)
        self.assertEqual([(r.month_branch,r.primary.ruling_element,r.sensitivity.ruling_element)
                          for r in result], [("丑","water","earth"),("寅","wood","wood")])

    def test_144_plain_branch_pairs(self):
        counts = Counter()
        for e,h in product(BRANCHES,repeat=2):
            counts[observe(e,h,upward=True).listed_phase,
                   observe(h,e,upward=False).listed_phase] += 1
        self.assertEqual(counts,{(False,False):39,(True,False):45,
                                 (False,True):21,(True,True):39})

    def test_720_and_8640_sensitivity(self):
        counts = Counter()
        changed = category_changed = 0
        for day,d in product(range(60),range(12)):
            chart = build_chart_structure(STEMS[day%10],BRANCHES[day%12],
                                          make_plate(BRANCHES[d],"子"))
            life = build_lifecycle(chart)
            for m in MONTHS:
                r = build_strength(chart,month_branch=m)
                l = r.lessons[0]
                if m == "寅":
                    counts[l.p105_upward_phase_or_lu,
                           l.upward.listed_phase or l.upward.lifecycle.stage == LifeStage.OFFICE] += 1
                    for p in r.positions:
                        ref = life.for_heaven(p.position.branch)
                        self.assertEqual(p.day_stem_to_heaven.lifecycle,ref.day_stem_to_heaven)
                        self.assertEqual(p.day_branch_to_heaven.lifecycle,ref.day_branch_to_heaven)
                        self.assertEqual(p.heaven_to_earth.lifecycle,ref.heaven_to_earth)
                a,b = l.position.main_season,l.position.earth_month_hypothesis
                changed += a != b
                category_changed += (a in STRONG) != (b in STRONG)
        self.assertEqual(counts,{(False,False):234,(False,True):36,
                                 (True,False):6,(True,True):444})
        self.assertEqual((changed,category_changed),(2880,1800))
