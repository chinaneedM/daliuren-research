from pathlib import Path
import runpy
import unittest

MOD = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                         "study/research/xiang-predicates-check-r4.py"))


class Predicates(unittest.TestCase):
    def test_cross_check(self):
        self.assertEqual(MOD["verify"](), {"rows": 25, "shapes": [8, 2, 1], "cart": (6, 10, 10)})

    def test_conflations(self):
        for path, bad in [
            (("predicates", 2, "object"), "卦之象"),
            (("predicates", -1, "anchor"), "蓋取諸離也"),
            (("predicates", 21, "subject"), "圣人"),
            (("shape", "codes", "旅"), "101100"),
            (("boat", "join"), "且"),
            (("cart", "lists", "six", 6), "癸卯"),
            (("cart", "lists", "special"), "卯酉卯"),
            (("cart", "hours", "conditional_yous", "庚"), "辛酉"),
            (("cart", "offset"), 5),
            (("cart", "exception", "乙巳7", 2), "卯酉卯"),
        ]:
            with self.subTest(path=path):
                data = node = MOD["load"]()
                for name in path[:-1]:
                    node = node[name]
                node[path[-1]] = bad
                with self.assertRaises(ValueError):
                    MOD["verify"](data)
