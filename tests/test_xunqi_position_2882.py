from pathlib import Path
import runpy
import unittest

P = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/xunqi-position-2882-r1.py"))


class RolePosition(unittest.TestCase):
    def test_shared_transmissions(self):
        v = P["verify"]()
        self.assertEqual([k for k in v if v[k][2]==1], ["己酉","庚戌","辛酉","壬戌"])
        self.assertEqual([k for k in v if v[k][2]==2], ["乙酉","丙戌","丁酉","戊戌"])
        self.assertEqual([k for k in v if v[k][2]==3], ["癸酉"])

    def test_no_caption_change(self):
        d = P["data"]()
        d["example"]["day"] = "辛酉"
        with self.assertRaises(ValueError):
            P["verify"](d)

    def test_no_rewording(self):
        d = P["data"]()
        d["example"]["claim"] = "旬奇入传"
        with self.assertRaises(ValueError):
            P["verify"](d)

    def test_moving_the_target_changes_the_question(self):
        d = P["data"]()
        d["rule"] = "丑丑亥亥子子"
        with self.assertRaises(ValueError):
            P["verify"](d)
