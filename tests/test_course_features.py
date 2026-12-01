"""Ordered course structure and source-limited labels."""
import unittest
from itertools import product
from collections import Counter

from daliuren.course_features import DirectLabel, build_course_features
from daliuren.foundation import BRANCHES, make_plate
from daliuren.structure import build_chart_structure
from daliuren.transmissions import STEMS, ELEMENT
from daliuren.generals import GENERATES
from daliuren.dungan import build_dungan_plate


def features(day, offset):
    return build_course_features(build_chart_structure(*day, make_plate(BRANCHES[offset], "子")))


class CourseTests(unittest.TestCase):
    def test_p18_names_preserve_source_count(self):
        examples = Counter()
        for day, d in product(range(60), range(12)):
            r = features(STEMS[day%10]+BRANCHES[day%12], d)
            lower = sum(x.direction=="LOWER_OVERCOMES" for x in r.transmission_result.overcoming)
            upper = sum(x.direction=="UPPER_OVERCOMES" for x in r.transmission_result.overcoming)
            if r.transmission_result.gate != "DIRECT_UNIQUE":
                self.assertFalse(r.direct_labels)
                continue
            expected = (DirectLabel.SHIRU, DirectLabel.CHONGSHEN) if lower==1 and upper==0 else (
                (DirectLabel.CHONGSHEN,) if lower==1 and upper>0 else (
                    (DirectLabel.YUANSHOU,) if lower==0 and upper==1 else ()))
            self.assertEqual(tuple(x.name for x in r.direct_labels), expected)
            if expected:
                examples[expected[0]] += 1
        self.assertEqual(set(examples), set(DirectLabel))

    def test_order_not_multiset(self):
        a,b = features("甲子",1).selected,features("庚午",11).selected
        self.assertEqual(a.branches,tuple("辰巳午"))
        self.assertEqual(b.branches,tuple("午巳辰"))
        self.assertEqual(sorted(a.branches), sorted(b.branches))
        self.assertTrue(a.forward_neighbors)
        self.assertTrue(b.reverse_neighbors)
        self.assertFalse(a.reverse_neighbors)
        self.assertNotEqual(a.steps,b.steps)

    def test_same_sequence_different_void(self):
        a,b,c = (features(day,1).selected for day in ("甲子","甲申","甲午"))
        self.assertEqual(a.branches,b.branches)
        self.assertEqual(a.branches,c.branches)
        self.assertFalse(a.void_sources)
        self.assertTrue(b.void_sources)
        self.assertTrue(c.all_void_either)
        self.assertFalse(c.all_xun_void)

    def test_conditional_is_not_selected(self):
        r=features("戊辰",6)
        self.assertIsNone(r.selected)
        self.assertEqual({x.branches for x in r.conditional},{tuple("亥巳亥"),tuple("巳亥巳")})
        self.assertTrue(all(x.distinct_positions==2 for x in r.conditional))
        self.assertFalse(r.direct_labels)

    def test_all_720_and_independent_fields(self):
        counts=Counter()
        for day,d in product(range(60),range(12)):
            stem,branch=STEMS[day%10],BRANCHES[day%12]
            chart=build_chart_structure(stem,branch,make_plate(BRANCHES[d],"子"))
            r=build_course_features(chart)
            tr=r.transmission_result
            counts[r.selected is not None]+=1
            self.assertEqual(r.selected.branches if r.selected else None,tr.selected)
            self.assertEqual(tuple(x.branches for x in r.conditional),tr.conditional_projections)
            dungan=build_dungan_plate(stem,branch,chart.plate)
            for p in (r.selected,) if r.selected else r.conditional:
                T=p.branches
                self.assertEqual(p.all_earth,all(b in "辰戌丑未" for b in T))
                self.assertEqual(p.all_meng,all(b in "寅巳申亥" for b in T))
                self.assertEqual(p.all_in_lessons,all(b in [x.lesson.upper_branch for x in chart.lessons] for b in T))
                self.assertEqual(p.distinct_positions,len(set(T)))
                for slot,branch in zip(p.slots,T):
                    self.assertEqual(slot.position.branch,branch)
                    self.assertEqual(slot.palace_labels,dungan.for_heaven(branch))
                for chain,ordered in ((p.forward,T),(p.reverse,T[::-1])):
                    es=tuple(ELEMENT[b] for b in ordered)
                    self.assertEqual(chain.generates,GENERATES[es[0]]==es[1] and GENERATES[es[1]]==es[2])
                    self.assertEqual(chain.generates_day_stem,chain.generates and GENERATES[es[2]]==ELEMENT[stem])
                self.assertEqual(p.harmony_membership is not None,
                                 frozenset(T) in tuple(map(frozenset,("申子辰","亥卯未","寅午戌","巳酉丑"))))
        self.assertEqual(counts,{True:713,False:7})
