from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/ju-san-rescue-2907-r1.py"))

class JuSanRescue2907(unittest.TestCase):
    def test_census_and_source_vectors(self):
        c=M["verify"]()
        self.assertEqual((c["raw2Unique"],c["raw3Unique"],c["dedup3Unique"]),(1728,4392,3060))
    def test_duplicate_fields_not_silent_deduplication(self):
        r2,r3,u3=M["scopes"](3,3,0)
        self.assertEqual(r2,[0,2,0,0,0])
        self.assertEqual(r3,[1,2,0,0,0])
        self.assertEqual(u3,[1,1,0,0,0])
        self.assertFalse(M["unique_high"](u3))
    def test_support_direction(self):
        self.assertTrue(M["gen"](0,1))
        self.assertFalse(M["gen"](1,0))
        self.assertTrue(M["ke"](1,3))
    def test_rescue_geometry_keeps_order_unknown(self):
        import json
        a=json.loads(M["DATA"].read_text(encoding="utf-8"))
        self.assertEqual(M["rescue_geometry"](a["rescue"]),"子未寅")
        self.assertEqual(a["rescue"]["order_evidence"],"UNKNOWN")

    def test_xin_mao_eleventh_month_general_geometry(self):
        import json
        v=json.loads(M["DATA"].read_text(encoding="utf-8"))["two_side"]
        B=M["B"]
        self.assertEqual((v["general"],v["hour"]),("丑","子"))
        self.assertEqual(B[(B.index(v["earth"])+B.index(v["general"])-B.index(v["hour"]))%12],"巳")
        self.assertEqual(B[(B.index(v["earth"])+B.index("亥")-B.index(v["hour"]))%12],"卯")
