from pathlib import Path
import runpy
import unittest
import json
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/zhonghuang-noble-route-2913-r1.py"))
class ZhonghuangNobleRoute2913(unittest.TestCase):
    def test_control_matrix(self):
        c,a,e=M["verify"]()
        self.assertEqual(c["day_set"],[11,12])
        self.assertEqual(c["hour_set"],[3,12])
        self.assertEqual(c["birth_set"],[2,3])
        self.assertEqual((c["daytime_A"][0],a["daytime_A"][0]),(10,11))
    def test_wuzi_two_free_solutions(self):
        d=json.loads(M["DATA"].read_text(encoding="utf-8"))
        r=d["rows"][0]
        self.assertEqual([(M["B"][n],a,std) for n,a,std in M["candidates"](r)],[("丑",1,False),("卯",-1,True)])
    def test_strict_edge_trine_cannot_separate_same_plate(self):
        for o in range(12):
            got={M["trine"](M["B"][(e+o)%12],M["B"][e]) for e in range(12)}
            self.assertEqual(got,{o in (4,8)})
    def test_day_opposition_is_not_day_trine(self):
        self.assertTrue(M["opposition"]("戌","辰"))
        self.assertFalse(M["trine"]("戌","辰"))
        self.assertTrue(M["trine"]("戌","寅"))
