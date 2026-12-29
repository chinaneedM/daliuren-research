from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "study/research/lu-omissions-2875-r1.py"))


class HeadingCounts(unittest.TestCase):
    def test_sample_and_total(self):
        v = R["verify"]()
        self.assertEqual([v[k] for k in ("printed","unlisted","difference")], [2610,485,3])
        self.assertEqual([v[k] for k in ("sample_count","sample_missing","sample_cited")],
                         [270,44,43])

    def test_internal_empty_space_is_not_a_date(self):
        d = R["source"]()
        self.assertEqual(R["verify"]()["internal"], [(1570,10)])
        next(r for r in d["grid"] if r[:2]==[24,3])[-1][-10] = 90
        with self.assertRaises(ValueError):
            R["verify"](d)

    def test_do_not_conflate_absent_with_agreeing(self):
        d = R["source"]()
        d["additional"] = {}
        with self.assertRaises(ValueError):
            R["verify"](d)
