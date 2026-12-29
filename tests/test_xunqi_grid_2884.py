import runpy
import unittest
from pathlib import Path

G = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/xunqi-grid-2884-r1.py"))


class XunqiGrid(unittest.TestCase):
    def test_partition(self):
        v = G["verify"]()
        self.assertEqual(sum(v["partition"].values()), 720)
        self.assertEqual(v["occurrences"]["present"] - v["occurrences"]["initial"], 95)
        self.assertEqual(v["reverse"][0], "卯寅寅丑")

    def test_repeats_and_invalid(self):
        m = G["mark"]
        for triple, tag in [("丑子丑","13"),("子丑丑","23"),("子寅子","-"),
                            ("丑□子","?"),("辛亥未","?"),("丑子","?")]:
            self.assertEqual(m(triple,"丑"),tag)

    def test_failure_to_read_excludes_the_whole_cell(self):
        t = {b:dict(rows) for b, rows in G["R"]["TABLES"].items()}
        t["K"]["乙卯3"] = "亥酉□"
        _, changed, groups, _ = G["survey"](t)
        self.assertNotIn("乙卯3",changed)
        self.assertEqual(groups["excluded"],100)

    def test_omitted_key(self):
        t = {b:dict(rows) for b, rows in G["R"]["TABLES"].items()}
        del t["F"]["甲申5"]
        with self.assertRaises(ValueError):
            G["survey"](t)

    def test_cannot_equate_presence_with_initial(self):
        v = G["data"]()
        v["indicators"]["present"] = v["indicators"]["initial"]
        with self.assertRaises(ValueError):
            G["verify"](v)

    def test_do_not_silently_change_ancient_heading(self):
        v = G["data"]()
        v["reverse_source"] = v["reverse_source"].replace("干上寅","干上卯")
        with self.assertRaises(ValueError):
            G["reverse"](v)
