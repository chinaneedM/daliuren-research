"""Research-only annual reconstruction controls and falsification."""
import runpy
import unittest
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=runpy.run_path(str(ROOT/"study/research/datong-annual-2866-r1.py"))
D=json.loads((ROOT/"study/data/datong-annual-2866-r1.json").read_text(encoding="utf-8"))

class DatongAnnual2866(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(R["verify"](),dict(rows=84,controls=13,fixed_matches=7,holdout_days=6))
    def test_reverse_and_holdout(self):
        self.assertLess(D["no_reverse_matches"],13)
        self.assertEqual(next(r for r in R["solve"](1524,D) if r["general"]=="戌")["day"],"庚戌")
    def test_zhending_counterexample(self):
        a=next(r for r in D["case_comparison"] if r["name"]=="真定")
        self.assertEqual((a["expected"],a["modern"],a["conditional_fixed"]),("酉",["酉"],["戌"]))
