"""Compound features and independent finite-domain audits."""
import unittest
from collections import Counter
from itertools import product

from daliuren.compound_features import build_compound_features
from daliuren.foundation import BRANCHES, make_plate
from daliuren.generals import build_general_plate, GENERAL_IDS, GENERAL_ELEMENTS
from daliuren.structure import build_chart_structure
from daliuren.transmissions import STEMS, ELEMENT, OVERCOMES
from daliuren.dungan import build_dungan_plate


def chart(day, d, hour="子"):
    return build_chart_structure(*day, make_plate(BRANCHES[(BRANCHES.index(hour)+d)%12],hour))


class CompoundTests(unittest.TestCase):
    def test_all_720_stem_branch(self):
        counts = Counter()
        for i,d in product(range(60),range(12)):
            r=build_compound_features(chart(STEMS[i%10]+BRANCHES[i%12],d)).stem_branch
            for attr in ("own_generation","cross_generation","own_overcoming","cross_overcoming",
                         "own_drain","cross_drain","literal_double_stem_drain","both_growth",
                         "all_lower_generates","all_upper_generates"):
                counts[attr]+=getattr(r,attr)
            counts["growth_and_own_generation"]+=r.both_growth and r.own_generation
            counts["both_generation"]+=r.own_generation and r.cross_generation
            counts["both_overcoming"]+=r.own_overcoming and r.cross_overcoming
            counts["both_drain"]+=r.own_drain and r.cross_drain
            counts["own_and_literal"]+=r.own_drain and r.literal_double_stem_drain
        self.assertEqual(counts, {"own_generation":35,"cross_generation":25,
            "own_overcoming":36,"cross_overcoming":28,"own_drain":54,"cross_drain":40,
            "literal_double_stem_drain":32,"both_growth":13,"all_lower_generates":17,
            "all_upper_generates":9,"growth_and_own_generation":3,"both_generation":12,
            "both_overcoming":10,"both_drain":10,"own_and_literal":10})

    def test_p63_drain_and_stem_lodging(self):
        r=build_compound_features(chart("甲子",3)).stem_branch
        self.assertTrue(r.own_drain)
        self.assertFalse(r.literal_double_stem_drain)
        r=build_compound_features(chart("丁卯",4)).stem_branch
        self.assertTrue(r.stem_lodging_over_branch)
        self.assertFalse(r.branch_over_stem)

    def test_guan_gui_double_not_clamp(self):
        r=build_compound_features(chart("乙未",1)).selected
        self.assertEqual(r.ordered.branches,tuple("酉戌亥"))
        self.assertTrue(r.double_ghost)
        self.assertFalse(r.clamped_overcoming)

    def test_xun_head_in_lessons_not_transmissions(self):
        c=chart("癸亥",3)
        r=build_compound_features(c)
        self.assertEqual(r.selected.ordered.branches,tuple("辰未戌"))
        self.assertFalse(r.selected.xun_head_in_transmissions)
        self.assertEqual(c.lessons[2].lesson.upper_branch,"寅")
        self.assertFalse(r.selected.xun_head_initial_noble)

    def test_conditional_not_selected(self):
        r=build_compound_features(chart("戊辰",6))
        self.assertIsNone(r.selected)
        self.assertEqual(len(r.conditional),2)
        self.assertEqual({p.ordered.branches for p in r.conditional},
                         {tuple("亥巳亥"),tuple("巳亥巳")})

    def test_1440_day_night_and_legacy_subset(self):
        # 488 strict ordinary direct charts exclude the later p43 exception.
        count=Counter()
        ge=dict(zip(GENERAL_IDS,("earth","fire","fire","wood","earth","wood",
                                "earth","metal","earth","water","metal","water")))
        self.assertEqual(GENERAL_ELEMENTS,ge)
        for i,d,h in product(range(60),range(12),("子","卯")):
            day=STEMS[i%10]+BRANCHES[i%12]
            c=chart(day,d,h)
            r=build_compound_features(c)
            gp=build_general_plate(*day,c.plate)
            dp=build_dungan_plate(*day,c.plate)
            for p in (r.selected,) if r.selected else r.conditional:
                first=p.ordered.branches[0]
                a=ELEMENT[first]
                b=ELEMENT[c.plate.earth_under(first)]
                g=ge[gp.for_heaven(first).general_id]
                e=ELEMENT[day[0]]
                self.assertEqual(p.clamped_overcoming,OVERCOMES[b]==a and OVERCOMES[g]==a)
                self.assertEqual(p.double_ghost,OVERCOMES[a]==e and OVERCOMES[b]==e)
                self.assertEqual(p.xun_head_slots,tuple(j for j,x in enumerate(p.ordered.branches,1)
                                                        if x==dp.xun_head_branch))
                self.assertEqual(p.xun_tail_slots,tuple(j for j,x in enumerate(p.ordered.branches,1)
                                                        if x==dp.xun_tail_branch))
                self.assertEqual(p.xun_head_initial_noble,first==dp.xun_head_branch==gp.noble_heaven_branch)
            from daliuren.transmissions import analyze_transmissions
            tr=analyze_transmissions(*day,c.plate)
            if d not in (0,6) and tr.gate in ("DIRECT_UNIQUE","BIYONG","SHEHAI"):
                p=r.selected
                count["total"]+=1
                count["clamp"]+=p.clamped_overcoming
                count["double_generation"]+=p.double_generation
                count["inner_battle"]+=p.inner_battle
                count["outer_battle"]+=p.outer_battle
                count["extended"]+=p.two_xun_void_other_sky
        self.assertEqual(count,{"total":976,"clamp":167,"double_generation":8,
                                "inner_battle":107,"outer_battle":36,"extended":2})
