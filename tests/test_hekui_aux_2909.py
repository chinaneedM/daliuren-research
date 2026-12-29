from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/hekui-aux-2909-r1.py"))
class HekuiAux2909(unittest.TestCase):
    def test_geometry_and_source_controls(self):
        a,b=M["verify"]()
        self.assertEqual((a["same"],a["flip"]),(864,864))
    def test_same_general_and_opposite_general(self):
        a,b=M["census"]()
        self.assertEqual(b[10],0)
        self.assertEqual(b[4],144)
    def test_wuzi_suspected_noble_not_silently_substituted(self):
        B=M["B"]
        self.assertEqual(M["general"](B.index("卯"),7,B.index("寅")),"螣蛇")
        self.assertNotEqual(M["general"](B.index("丑"),7,B.index("寅")),"螣蛇")
        self.assertNotEqual(M["general"](B.index("未"),7,B.index("寅")),"螣蛇")
