from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/fanyin-po-2879-r1.py"))


class FanYin(unittest.TestCase):
    def test_coverage(self):
        v = R["verify"]()
        self.assertEqual(v["complete"], {"K":54,"T":54,"D":52,"F":54})
        self.assertEqual(len(v["overlaps"]), 6)

    def test_choice_vs_unique(self):
        r = dict(R["walk"](R["data"]()))
        self.assertEqual(r["乙亥"]["paths"][2:4], ["巳亥巳","巳亥寅"])
        self.assertEqual(r["辛亥"]["paths"][2:4], ["巳亥寅","巳亥寅"])
        self.assertEqual(r["乙未"]["paths"], ["戌辰戌","戌辰丑","戌辰丑","戌辰丑","戌辰戌"])

    def test_repeated_is_not_a_choice(self):
        r = dict(R["walk"](R["data"]()))
        self.assertEqual(r["甲申"]["mode"], "重")
        self.assertEqual(r["甲子"]["mode"], "涉")
        self.assertNotIn("丁未", r)

    def test_two_different_objects(self):
        d = R["data"]()
        d["zongjing"]["small"][3] = "子"
        with self.assertRaises(ValueError):
            R["verify"](d)
        d = R["data"]()
        d["bingheng"]["example"] = "巳亥寅"
        with self.assertRaises(ValueError):
            R["verify"](d)
