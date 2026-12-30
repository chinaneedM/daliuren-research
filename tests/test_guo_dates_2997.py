from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/guo-dates-2997-r1.py"))
dates = M["series"]()
label = M["label"]


class GuoDates(unittest.TestCase):
    def test_anchors(self):
        self.assertEqual([y-x for x,y in zip(dates,dates[1:])],[29,30,29,30,30,29])
        self.assertEqual(M["elapsed"](),(134,162))
        self.assertEqual(label(dates[5])[0],"1641-05-10")
        self.assertEqual(label(dates[6]-1)[0],"1641-06-07")
        with self.assertRaises(ValueError):
            M["series"](("戊寅","丁巳"))

    def test_event_dates(self):
        self.assertEqual([label(dates[2]+n-1)[1] for n in (19,20,21,22,25)],
                         ["乙未","丙申","丁酉","戊戌","辛丑"])
        self.assertEqual(label(dates[0]+27)[:2],("1641-01-09","乙巳"))
        self.assertEqual(label(dates[0]+22)[1],"庚子")

    def test_unseen_months(self):
        S = M["S"]
        self.assertEqual(S["offsets"](M["CONTROL"],M["MONTHS"]),[10]*5)
        self.assertEqual(S["lengths"](list(map(S["start"],M["MONTHS"]))),[30,29,30,29])
        self.assertEqual(S["lengths"](M["CONTROL"]),[30,29,30,29])
        self.assertEqual(S["start"](M["MONTHS"][-1]),S["start"](S["PRINT"][0]))
