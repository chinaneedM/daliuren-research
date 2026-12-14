import copy
import json
import unittest

from scripts.context_archive_r3 import FIELD, ROOT, STATE, audit, pack, unpack
from scripts.context_location_ref_r3 import load_location


class ContextArchiveR3Tests(unittest.TestCase):
    def test_unicode_and_whitespace_round_trip(self):
        for value in ("", "\n", "[object Object]\r\n甲😀 e\u0301\n", "甲" * 100 + "\n"):
            manifest, chunks = pack(value, 7)
            self.assertEqual(unpack(manifest, chunks), value)
            self.assertTrue(all(len(c.encode("utf-8")) <= 7 for c in chunks))

    def test_rejects_corruption_and_order(self):
        manifest, chunks = pack("甲乙丙丁", 4)
        for changed in (chunks[::-1], chunks[:-1], chunks + ["x"], ["壬"] + chunks[1:]):
            with self.assertRaises(ValueError):
                unpack(manifest, changed)
        for key, wrong in (("sha256", "bad"), ("bytes", -1), ("codepoints", -1)):
            bad = copy.deepcopy(manifest)
            bad[key] = wrong
            with self.assertRaises(ValueError):
                unpack(bad, chunks)
        bad = copy.deepcopy(manifest)
        bad["chunks"][0]["index"] = 1
        with self.assertRaises(ValueError):
            unpack(bad, chunks)

    def test_invalid_inputs(self):
        with self.assertRaises(TypeError):
            pack([])
        for limit in (0, 3, True, 16385):
            with self.assertRaises(ValueError):
                pack("abc", limit)

    def test_real_state_read_only(self):
        path = ROOT / STATE
        before = path.read_bytes()
        state = json.loads(before)
        report = audit()
        self.assertTrue(report["roundtrip"])
        self.assertEqual(report["field"], FIELD)
        self.assertEqual(report["bytes"], len(load_location(state[FIELD], lambda p: (ROOT / p).read_bytes()).encode("utf-8")))
        self.assertFalse(report["consumers"]["unreadable"])
        self.assertEqual(path.read_bytes(), before)
        self.assertIn("scripts/verify_project_state.py", report["consumers"]["literal_matches"])
