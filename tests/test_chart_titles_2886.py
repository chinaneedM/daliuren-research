import runpy
import unittest
from pathlib import Path

H = runpy.run_path(str(Path(__file__).resolve().parents[1] / "study/research/chart-titles-2886-r1.py"))


class TitleAndWord(unittest.TestCase):
    def test_same_opening(self):
        z = H["verify"]()
        self.assertEqual((len(z["fu"]),len(z["fan"])),(3,2))
        self.assertEqual(z["minor_title"],["未"])

    def test_no_number_override(self):
        v = H["data"]()
        v["heads"]["F"][2][0] = "酉未"
        with self.assertRaises(ValueError):
            H["verify"](v)

    def test_duplicate_individual_day(self):
        with self.assertRaises(ValueError):
            H["assign"]([["丑巳","酉丑巳"],["三己","未亥卯"],["巳酉","亥卯未"]])

    def test_no_repair_of_caption(self):
        d = H["data"]()
        d["labels"][0] = "自信"
        with self.assertRaises(ValueError):
            H["verify"](d)

    def test_do_not_replace_the_figure_from_prose(self):
        for k,i,t in [("甲寅4",3,"丑亥亥"),("己未1",2,"未丑戌")]:
            d = H["data"]()
            d["readings"][k][i] = t
            with self.assertRaises(ValueError):
                H["verify"](d)
