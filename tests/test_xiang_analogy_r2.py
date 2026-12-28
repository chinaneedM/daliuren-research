"""Research-only replay; no predictive or production rule claims."""
import unittest
import runpy
from pathlib import Path

R = runpy.run_path(str(Path(__file__).resolve().parents[1]/"study"/"research"/"xiang-analogy-check-r2.py"))

class XiangAnalogyResearchR2(unittest.TestCase):
    def test_replay_r1_and_r2(self):
        self.assertEqual(R["verify"](), {"rows":27,"source_keys":19,"distinct_horse_cells":2,"nontransitive_example":True,"prior_r1_rows":30})
