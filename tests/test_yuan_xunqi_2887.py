import runpy
import unittest
from pathlib import Path

Y = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/yuan-xunqi-2887-r1.py"))


class RevisionEffects(unittest.TestCase):
    def test_positions_not_branches(self):
        changed = Y["verify"]()
        self.assertEqual(changed["乙卯3"],"21")
        self.assertNotIn("辛卯3",changed)
        self.assertNotIn("甲辰5",changed)

    def test_no_substitution_from_note(self):
        x = Y["R"]["read"](Y["data"]()["name"])
        x["edits"][0]["seq"] = x["edits"][0]["before"]
        with self.assertRaises(ValueError):
            Y["effects"](x)

    def test_all_four_vs_only_six(self):
        d = Y["data"]()
        d["agreement"].append("乙卯9")
        with self.assertRaises(ValueError):
            Y["verify"](d)

    def test_counting_origin(self):
        d = Y["data"]()
        d["examples"]["丁卯3"]["丑"] = 2
        with self.assertRaises(ValueError):
            Y["verify"](d)
