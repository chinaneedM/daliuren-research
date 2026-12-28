"""Regression for research-only conditional dates; no external ephemeris dependency."""
import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "study/research/jiashen-calendar-2863-r1.py"
DATA = ROOT / "study/data/jiashen-calendar-2863-r1.json"

class JiashenCalendar2863Test(unittest.TestCase):
    def test_reconstruction(self):
        self.assertEqual(runpy.run_path(str(SCRIPT))["verify"](),
                         dict(no_date=2, match=7, mismatch=1, boundary=1))

    def test_counterfactual_and_original_separate(self):
        rows = {r[0]: r for r in json.loads(DATA.read_text(encoding="utf-8"))["rows"]}
        self.assertIsNone(rows["广陵原题"][6])
        self.assertEqual(rows["广陵前邻"][8], rows["广陵后邻"][8])
        self.assertEqual(rows["广陵前邻"][10], ["子"])
        self.assertEqual(rows["广陵后邻"][10], ["戌"])
        self.assertIsNone(rows["日晕原题"][6])
        self.assertEqual(rows["日晕校读"][8], "庚午")
        self.assertEqual(rows["新安"][10], ["子", "亥"])
