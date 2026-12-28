"""Independent replay of historical qi, not a production rule change."""
import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = runpy.run_path(str(ROOT/"study/research/datong-pingqi-2864-r1.py"))
D = json.loads((ROOT/"study/data/datong-pingqi-2864-r1.json").read_text(encoding="utf-8"))

class DatongPingqi2864(unittest.TestCase):
    def test_witness_counts(self):
        self.assertEqual(R["verify"](D),(
            dict(total=25,clear=21,small_last=21,small_first=4,unresolved=4),
            dict(total=11,pingqi_date_match=2,modern_date_match=11)))
    def test_boundary_is_model_dependent(self):
        self.assertEqual(D["lichun_boundary"]["stamp"],"1644-02-05T17:49:39")
        self.assertEqual(D["lichun_boundary"]["seconds_after_start"],2979)
        by_name = {r["name"]:r for r in D["prior_case_comparison"]}
        self.assertEqual(by_name["新安"]["pingqi_generals"],["子"])
        self.assertEqual(by_name["新安"]["modern_generals"],["子","亥"])
        self.assertEqual(by_name["广陵前邻"]["pingqi_generals"],["子"])
        self.assertEqual(by_name["广陵后邻"]["pingqi_generals"],["戌"])
    def test_historical_1482_control(self):
        t,day,last,first = R["qi"](1482,10)
        self.assertEqual((day,last,first),("甲子","夜子初二刻","夜子初三刻"))
