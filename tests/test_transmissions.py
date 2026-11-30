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
    def test_all_720_cores_and_known_direct_population(self):
        direct = Counter()
        special = Counter()
        for i in range(60):
            stem, branch = STEMS[i%10], BRANCHES[i%12]
            for D in range(12):
                with self.subTest(day=stem+branch,D=D):
                    p = make_plate(BRANCHES[D],"子")
                    x = analyze_transmissions(stem,branch,p)
                    self.assertTrue(x.rule_ids)
                    if x.selected is None:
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
        self.assertEqual(direct,Counter({True:488,False:6}))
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
