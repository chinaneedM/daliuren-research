import runpy
import unittest
from pathlib import Path

CHECK = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           "study/research/xiang-witness-check-r3.py"))


class WitnessTest(unittest.TestCase):
    def test_probe_and_ambiguity(self):
        result = CHECK["verify"]()
        self.assertEqual((result["weather_rows"], result["no_order"], result["min_horse_probes"]),
                         (9, 3, 2))

    def test_reject_false_readings(self):
        for path, value in [
            (("sources", "G", "title"), "景祐六壬神定經"),
            (("weather", 0, "order"), "雷→雨"),
            (("weather", 1, "layer"), "正文"),
            (("weather", 2, "condition"), "春夏"),
            (("weather", 8, "upper"), "丑"),
            (("same_volume", -1, "reference"), "地盘"),
            (("dragon", 2, 3), "駹"),
            (("dragon", 3, 3), "龍"),
            (("readings", 0, 2), "刑"),
            (("sounds", "型"), "*[ɢ]ˤeŋ"),
        ]:
            with self.subTest(path=path):
                data = node = CHECK["read"]()
                for key in path[:-1]:
                    node = node[key]
                node[path[-1]] = value
                with self.assertRaises(ValueError):
                    CHECK["verify"](data)
