from fractions import Fraction as F
from pathlib import Path
import runpy
import unittest


R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       'study/research/eclipse-offsets-2951-r1.py'))
D, diff = R["D"], R["differences"]


class AlmanacControls(unittest.TestCase):
    def test_chronology(self):
        self.assertEqual([R["cycle"]("乙酉",d) for d in (15,25,26)], ["己亥","己酉","庚戌"])
        self.assertEqual([R["cycle"]("乙卯",d) for d in (4,20,21,22)], ["戊午","甲戌","乙亥","丙子"])

    def test_unequal_radices(self):
        for c in (94,99,100,101,120):
            self.assertEqual(R["duration_error"](4,100,c),0)
            self.assertEqual(R["duration_error"](4,100,c)-R["duration_error"](4,99,c),F(1,99))
        self.assertEqual(R["duration_error"](5,100,100),4)
        self.assertEqual(R["units"](D["end"])-R["units"](D["start"]),F(132814,10000))

    def test_four_ke_is_an_input(self):
        r=D["maximum"]["山西"]
        self.assertEqual(r[:3],["酉","初",4])
        self.assertEqual(R["units"](r),R["units"](["酉","正",0,93,60]))
        for invalid in (["酉","初",5,0,0], ["酉","初",1,100,0], ["酉","初",1,1,100]):
            with self.assertRaises(ValueError):
                R["units"](invalid)

    def test_explicit_and_omitted_digits(self):
        direct=diff()
        self.assertEqual(len(direct),9)
        self.assertEqual({p for p,v in direct.items() if abs(v)>F(9,100)},{"四川"})
        self.assertEqual(direct["浙江"],F(-9,100))
        self.assertEqual(direct["山东"],F(-3,100))
        self.assertEqual(direct["四川"],3600+F(6,100))
        extra=diff(omit_zero=True)
        self.assertEqual({p:extra[p] for p in extra.keys()-direct.keys()},
                         {"贵州":F(3,100),"云南":F(3,100)})
        self.assertEqual(diff(half_override={"四川":"初"})["四川"],F(6,100))
        self.assertEqual(D["maximum"]["四川"][1],"正")

    def test_resolution_does_not_imply_unique_seconds(self):
        for z in (False,True):
            close=[c for c in range(94,201)
                   if all(abs(x)<=F(9,c) for g,x in diff(c,omit_zero=z).items() if g!="四川")]
            self.assertEqual(close,[99,100,101,102])

    def test_no_global_sign_flip(self):
        pairs=R["align_qing"]()
        self.assertEqual(len(pairs),12)
        self.assertEqual({p for p,(a,b) in pairs.items() if a!=b},{"山东","山西","浙江","福建"})
        self.assertEqual(sum(a==-b for a,b in pairs.values()),1)
        extra=R["align_qing"](provisional=True)
        self.assertEqual(extra,{**pairs,"江西":(10,-10),"门川":(-52,-52)})
        self.assertEqual(pairs["山东"],(-5,5))
