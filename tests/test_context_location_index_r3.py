import json
import unittest

from scripts.context_archive_r3 import FIELD, ROOT, STATE
from scripts.context_location_ref_r3 import load_location
from scripts.context_location_index_r3 import build_index, page, reconstruct, summarize


class ContextLocationIndexR3Tests(unittest.TestCase):
    def test_duplicates_and_unclassified_are_preserved(self):
        value = "[object Object]\nSESSION-0001 first\n勘误\nSESSION-0001 second\n"
        records = build_index(value, ["study/SESSION-0001-X.md"])
        report = summarize(value, records)
        self.assertEqual(report["numbered"], 2)
        self.assertEqual(report["repeated_ids"], 1)
        self.assertEqual(report["unclassified"], 3)
        self.assertEqual(reconstruct(records), value)
        self.assertEqual(page(records, identifier="SESSION-0001")["matches"], 2)
        self.assertEqual(page(records, unclassified=True)["matches"], 3)

    def test_ambiguous_and_unresolved_not_silenced(self):
        value = "SESSION-0001 x\nSESSION-0002 y"
        records = build_index(value, ["study/SESSION-0001-A.md", "study/SESSION-0001-B.md"])
        report = summarize(value, records)
        self.assertEqual(report["ambiguous"], 1)
        self.assertEqual(report["unresolved"], 1)

    def test_integrity_and_pagination(self):
        value = "\n".join("甲" * 900 for _ in range(5))
        records = build_index(value, [])
        result = page(records, limit=5)
        self.assertGreater(len(result["records"]), 0)
        self.assertIsNotNone(result["next"])
        self.assertLessEqual(len(json.dumps(result, ensure_ascii=False, separators=(",", ":"))), 3000)
        with self.assertRaises(ValueError):
            reconstruct(records[::-1])
        records[0]["text"] = "changed"
        with self.assertRaises(ValueError):
            reconstruct(records)

    def test_oversized_single_record_is_explicit(self):
        with self.assertRaises(ValueError):
            page(build_index("甲" * 4000, []))

    def test_real_state_roundtrip(self):
        path = ROOT / STATE
        before = path.read_bytes()
        state = json.loads(before)
        value = load_location(state[FIELD], lambda p: (ROOT / p).read_bytes())
        records = build_index(value, state["current_work_files"])
        report = summarize(value, records)
        self.assertEqual(report["lines"], value.count("\n") + 1)
        self.assertEqual(reconstruct(records), value)
        self.assertEqual(before, path.read_bytes())
