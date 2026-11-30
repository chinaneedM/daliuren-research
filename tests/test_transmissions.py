"""Golden study vectors and finite-domain invariants for one explicit profile."""
import unittest
from collections import Counter
from daliuren.foundation import BRANCHES, Plate, make_plate
from daliuren.transmissions import analyze_transmissions, RULESET, STEMS

# Independently archived frozen answers and recomputation: 0538 and 0541.
VECTORS = (
    ("甲午","辰","巳","BIYONG","子亥戌"),
    ("乙丑","午","辰","DIRECT_UNIQUE","申戌子"),
    ("丙戌","申","卯","BIYONG","申丑午"),
    ("丁亥","亥","辰","DIRECT_UNIQUE","午丑申"),
    ("戊寅","子","酉","DIRECT_UNIQUE","申亥寅"),
    ("己卯","卯","子","DIRECT_UNIQUE","酉子卯"),
    ("庚辰","午","未","DIRECT_UNIQUE","卯寅丑"),
    ("辛未","辰","午","DIRECT_UNIQUE","午辰寅"),
    ("壬申","申","申","FUYIN_WITHOUT_OVERCOMING","亥申寅"),
    ("癸亥","丑","丑","FUYIN_WITH_OVERCOMING","丑戌未"),
    ("丁丑","亥","巳","FANYIN_WITHOUT_OVERCOMING","亥未丑"),
    ("丁卯","申","辰","SHEHAI","未亥卯"),
    ("己巳","亥","辰","SHEHAI","酉辰亥"),
    ("丙寅","丑","辰","YAOKE_HAO_SHI","亥申巳"),
    ("戊辰","未","辰","YAOKE_TAN_SHE","亥寅巳"),
    ("庚午","巳","辰","MAOXING_YANG","戌未酉"),
    ("己巳","巳","辰","MAOXING_YIN","申申午"),
    ("戊午","巳","辰","BIEZE_YANG","寅午午"),
    ("辛未","未","辰","BIEZE_YIN","亥丑丑"),
    ("甲寅","丑","辰","BAZHUAN_YANG","丑亥亥"),
    ("丁未","未","辰","BAZHUAN_YIN","亥戌戌"),
)
class TransmissionTests(unittest.TestCase):
    def test_frozen_mastery_vectors(self):
        for day, general, hour, gate, expected in VECTORS:
            with self.subTest(day=day, general=general, hour=hour):
                x = analyze_transmissions(*day, make_plate(general,hour))
                self.assertEqual(x.selected, tuple(expected))
                self.assertEqual(x.gate, gate)
                self.assertEqual(x.status, "RESOLVED_WITHIN_RULESET")
                self.assertEqual(x.ruleset, RULESET)
    def test_fanyin_unmatched_both_days(self):
        for day in ("戊辰","戊戌"):
            x = analyze_transmissions(*day, make_plate("午","子"))
            self.assertIsNone(x.selected)
            self.assertEqual(x.gate, "FANYIN_ALL_UNMATCHED")
            self.assertEqual(set(x.conditional_projections), {tuple("亥巳亥"), tuple("巳亥巳")})
            self.assertIn("DLR-OPEN-0035", x.issue_ids)
    def test_actual_stem_not_lodging_and_direction(self):
        x = analyze_transmissions("戊","子",make_plate("午","子"))
        self.assertIn((2,"LOWER_OVERCOMES"), [(y.lesson,y.direction) for y in x.overcoming])
        self.assertEqual(x.selected, tuple("午子午"))
    def test_shehai_trace_and_remote_priority(self):
        x = analyze_transmissions("丁","卯",make_plate("申","辰"))
        self.assertEqual(x.ranked_sources, ((3,"未","卯",1),(4,"亥","未",2)))
        y = analyze_transmissions("丙","寅",make_plate("丑","辰"))
        self.assertEqual(y.remote_upper, ("亥",))
        self.assertEqual(y.remote_lower, ("申",))
    def test_eight_special_skips_remote(self):
        x = analyze_transmissions("甲","寅",make_plate("丑","辰"))
        self.assertEqual(x.source_count,2)
        self.assertIsNone(x.remote_upper)
        self.assertEqual(x.selected,tuple("丑亥亥"))
    def test_p43_same_meng_specific_exception(self):
        # SESSION-0113 re-read pp42-44, later than the strict 0068 population.
        x = analyze_transmissions("戊","辰",make_plate("未","子"))
        self.assertEqual(x.parity_initials, ("子","午"))
        self.assertEqual(x.ranked_sources, ((1,"子","巳",0),(4,"午","亥",0)))
        self.assertEqual(x.gate,"SHEHAI_SAME_MENG_LOWER_COURSE_ORDER")
        self.assertEqual(x.selected,tuple("子未寅"))
        self.assertIn("DLR-OPEN-0035",x.issue_ids)

    def test_all_ordinary_unmatched_boundaries(self):
        for day,D,initials in (("丁卯",1,"辰申"),("癸酉",9,"午戌"),
                               ("壬子",8,"卯未"),("乙卯",7,"午戌"),
                               ("壬戌",8,"卯未")):
            with self.subTest(day=day,D=D):
                x = analyze_transmissions(*day,make_plate(BRANCHES[D],"子"))
                self.assertEqual(x.gate,"DIRECT_ALL_UNMATCHED")
                self.assertIsNone(x.selected)
                self.assertEqual(set(x.priority_initials),set(initials))
                self.assertEqual(x.parity_initials,())
                self.assertEqual({t[0] for t in x.conditional_projections},set(initials))

    def test_all_720_cores_and_known_direct_population(self):
        direct = Counter()
        special = Counter()
        gates = Counter()
        unresolved = []
        for i in range(60):
            stem, branch = STEMS[i%10], BRANCHES[i%12]
            for D in range(12):
                with self.subTest(day=stem+branch,D=D):
                    p = make_plate(BRANCHES[D],"子")
                    x = analyze_transmissions(stem,branch,p)
                    gates[x.gate]+=1
                    self.assertTrue(x.rule_ids)
                    if x.selected is None:
                        unresolved.append((stem+branch,D))
                        self.assertEqual(x.status,"UNRESOLVED")
                        self.assertTrue(x.conditional_projections)
                        self.assertTrue(x.issue_ids)
                    else:
                        self.assertEqual(len(x.selected),3)
                        self.assertTrue(all(b in BRANCHES for b in x.selected))
                        self.assertFalse(x.conditional_projections)
                    if D in (0,6):
                        special[(D,x.selected is not None)]+=1
                    elif x.overcoming:
                        direct[x.selected is not None]+=1
                    # Selected-hour/month-general aliases with same D must not affect transmissions.
                    self.assertEqual(x,analyze_transmissions(stem,branch,make_plate(BRANCHES[(D+3)%12],"卯")))
        # 0068 strict legacy 488/494 excluded even the p43 same-Meng case.
        # 0113 confirmed one additional case within this named profile.
        self.assertEqual(direct,Counter({True:489,False:5}))
        self.assertEqual(set(unresolved),{("丁卯",1),("癸酉",9),("壬子",8),("乙卯",7),("壬戌",8),("戊辰",6),("戊戌",6)})
        self.assertEqual(gates["SHEHAI_SAME_MENG_LOWER_COURSE_ORDER"],1)
        self.assertEqual(sum(gates.values()),720)
        self.assertEqual(special,Counter({(0,True):60,(6,True):58,(6,False):2}))
    def test_invalid_inputs_and_unknown_profile(self):
        p = make_plate("子","子")
        for day in ("甲丑","甲甲","天子"):
            with self.assertRaises(ValueError):
                analyze_transmissions(*day,p)
        with self.assertRaises(ValueError):
            analyze_transmissions("甲","子",p,ruleset="UNREVIEWED")
        with self.assertRaises(ValueError):
            analyze_transmissions("甲","子",Plate("子","子",1))

if __name__ == "__main__":
    unittest.main()
