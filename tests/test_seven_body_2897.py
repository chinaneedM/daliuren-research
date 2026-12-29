from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/seven-body-2897-r1.py"))
class SevenBody2897(unittest.TestCase):
    def test_census(self):
        a=M["verify"]()
        self.assertEqual(a["prose"],{"direct":1,"earth":5,"reverse":2,"any_shift":6})
        self.assertEqual(a["diagram"],{"direct":1,"earth":5,"reverse":2,"any_shift":5})
    def test_mixed_parity(self):
        for s in ("丑申辰午寅","丑申辰未卯"):
            self.assertEqual(M["matching_shifts"](s,"子寅辰午申"),[])
    def test_duplicate_preserved(self):
        self.assertEqual(M["matching_shifts"]("寅申戌辰戌","子寅辰午申"),[])
        self.assertEqual(M["min_replacements"]("寅申戌辰戌","寅辰午申戌"),1)
    def test_wrong_offset_is_not_coordinate_recovery(self):
        self.assertEqual(M["matching_shifts"]("寅申戌辰子","子寅辰午申"),[4])
        self.assertFalse(M["fits"](M["shift"]("寅申戌辰子",-2),"子寅辰午申"))
