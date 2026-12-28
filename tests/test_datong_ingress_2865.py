"""Winter-only historical reconstruction and rival-epoch controls."""
import runpy
import unittest
from pathlib import Path
R=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/datong-ingress-2865-r1.py"))

class DatongIngress2865(unittest.TestCase):
    def test_exact_replay(self):
        self.assertEqual(R["verify"](),dict(controls=4,conditions=30,cases=2))
    def test_recovered_1594(self):
        a=R["cross"](1594,"亥")
        self.assertEqual((a["stamp"],a["day"],a["ke"]),("1594-02-25T14:09:52","乙酉","未正初刻"))
        self.assertEqual(R["cross"](1594,"亥",1384)["stamp"],"1594-02-24T04:28:52")
    def test_domain_guard(self):
        with self.assertRaises(KeyError):
            R["cross"](1644,"戌")
        with self.assertRaises(ValueError):
            R["yellow"](R["F"]("9"))
