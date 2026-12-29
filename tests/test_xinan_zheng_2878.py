from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/xinan-zheng-2878-r1.py"))


class Zheng(unittest.TestCase):
    def test_qian_and_lu(self):
        x, _ = R["verify"]()
        self.assertEqual(x["lengths"], (29,30,30,29))
        self.assertEqual([str(x) for x in x["dates"]["春分"]], ["1641-03-20","1641-03-22"])

    def test_early_switch(self):
        x, _ = R["verify"]()
        self.assertEqual(x["charts"], {"子":"酉寅寅未","亥":"申子丑巳"})

    def test_coverage(self):
        _, j = R["verify"]()
        self.assertEqual(j["shared"], 18)
        self.assertEqual(len(j["unlisted"]), 4)
        self.assertNotIn("小寒", j["unlisted"])

    def test_distinct_sources(self):
        d = R["data"]()
        d["qian_title"]["day"] = 10
        with self.assertRaises(ValueError):
            R["verify"](d)
        d = R["data"]()
        d["p276"][-1][2] += 1
        with self.assertRaises(ValueError):
            R["verify"](d)
