"""The diagram, a second reading and an inferred correction are different records."""
import json
from pathlib import Path
import unittest

DATA = Path(__file__).resolve().parents[1] / "study/data"
B = "子丑寅卯辰巳午未申酉戌亥"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


class MarginalNotes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = load("jingwei-notes-and-xinmao-2837-r1.json")
        cls.by_key = {x["key"]: x for x in cls.d["rows"]}

    def test_old_readings_are_still_distinct(self):
        jg = {x["key"]: x for x in load("jingwei-parity-2812-r1.json")["rows"]}
        z = load("zhizhi-eighty-two-2820-r1.json")["rows"]
        for k, r in self.by_key.items():
            self.assertEqual(r["locator"], jg[k]["location"])
            for source in ("J", "G"):
                self.assertEqual(r["main"][source][0], jg[k][source])
            if k in z:
                self.assertEqual(z[k]["Z"], r["main"]["417"])
                self.assertEqual(z[k]["G"], r["main"]["G"])
            self.assertNotEqual(r["main"]["417"][0], r["main"]["G"][0])
            self.assertEqual(len({r["main"][s] for s in ("417", "UW", "NCL")}), 1)

    def test_two_yi_cases(self):
        a, b = self.by_key["乙酉6"], self.by_key["乙卯6"]
        self.assertEqual(a["main"]["J"], "午丑□")
        self.assertEqual(a["reading"], "CONDITIONAL_READING")
        self.assertEqual(a["secondary"], "亥" + a["main"]["J"][:2])
        self.assertEqual(b["reading"], "WRITTEN_SIDE_SEQUENCE")
        self.assertEqual(b["secondary"], "午丑申")
        self.assertEqual((a["after_parity"], b["after_parity"]), ("亥", "午戌"))
        self.assertEqual((b["ground"]["午"], b["ground"]["戌"]), ("亥", "卯"))
        for r in (a, b):
            first = B.index(r["parity_then_rank"])
            self.assertEqual(r["secondary"], "".join(B[(first - 5 * j) % 12] for j in range(3)))

    def test_variant_extent(self):
        x = self.by_key["辛卯3"]
        self.assertEqual(x["positions_zhizhi"], {"417": [228, "上"], "UW": 457, "NCL": 412})
        self.assertEqual(x["secondary"], x["main"]["G"])
        self.assertEqual(self.by_key["丁亥5"]["secondary"], "未")
        self.assertEqual(self.d["alternative_proof"]["丁亥5"]["manual_chart"], "未卯亥")
        self.assertIsNone(self.by_key["戊辰7"]["secondary"])
