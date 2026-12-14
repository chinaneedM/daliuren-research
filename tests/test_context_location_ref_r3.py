import copy
import json
import unittest

from scripts.context_archive_r3 import FIELD, ROOT, STATE
from scripts.context_location_ref_r3 import (
    append_location, compact_location, load_location, make_reference,
)


class ContextLocationRefR3Tests(unittest.TestCase):
    def test_legacy_passthrough_needs_no_archive(self):
        def forbidden(path):
            self.fail("legacy must not call reader")
        self.assertEqual(load_location("甲\n", forbidden), "甲\n")
        self.assertEqual(append_location("甲", "\n乙", forbidden), "甲\n乙")

    def test_reference_append_and_compact(self):
        original = "[object Object]\r\n甲😀\n"
        ref, raw = make_reference(original)
        store = {ref["archive_path"]: raw}
        read = store.__getitem__
        self.assertEqual(load_location(ref, read), original)
        updated = append_location(ref, "\n勘误 e\u0301", read)
        self.assertEqual(ref["append_suffix"], "")
        self.assertEqual(load_location(updated, read), original + "\n勘误 e\u0301")
        new, data = compact_location(updated, read)
        store[new["archive_path"]] = data
        self.assertEqual(load_location(new, read), load_location(updated, read))
        self.assertEqual(new["append_suffix"], "")
        self.assertEqual(store[ref["archive_path"]], raw)

    def test_tampering_and_missing_archive_rejected(self):
        ref, raw = make_reference("甲乙")
        for key, invalid in (("archive_path", "../x"), ("archive_sha256", "0"*64),
                             ("archive_utf8_bytes", True), ("archive_codepoints", 3),
                             ("schema", "other"), ("append_suffix", [])):
            bad = copy.deepcopy(ref)
            bad[key] = invalid
            with self.assertRaises(ValueError):
                load_location(bad, lambda path: raw)
        with self.assertRaises(ValueError):
            load_location(ref, lambda path: "壬乙".encode("utf-8"))
        with self.assertRaises(KeyError):
            load_location(ref, {}.__getitem__)
        with self.assertRaises(TypeError):
            load_location(ref, lambda path: raw.decode("utf-8"))

    def test_empty_and_exact_line_endings(self):
        for original in ("", "\n", "\r\n", "甲\r乙\n\n"):
            ref, raw = make_reference(original)
            self.assertEqual(load_location(ref, lambda path: raw), original)

    def test_real_state_simulated_migration_and_rollback(self):
        path = ROOT / STATE
        before = path.read_bytes()
        state = json.loads(before)
        original = state[FIELD]
        ref, raw = make_reference(original)
        store = {ref["archive_path"]: raw}
        simulated = dict(state)
        simulated[FIELD] = ref
        self.assertEqual(load_location(simulated[FIELD], store.__getitem__), original)
        self.assertLess(len(json.dumps(ref, ensure_ascii=False).encode("utf-8")),
                        len(original.encode("utf-8")))
        # A compatibility rollback restores the same semantic JSON object.
        simulated[FIELD] = load_location(simulated[FIELD], store.__getitem__)
        self.assertEqual(simulated, state)
        self.assertEqual(path.read_bytes(), before)
