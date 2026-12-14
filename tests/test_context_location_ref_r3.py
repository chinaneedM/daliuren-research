import copy
import json
import unittest
import subprocess
import tempfile
from pathlib import Path

from scripts.context_archive_r3 import FIELD, ROOT, STATE
from scripts.context_location_ref_r3 import (
    append_location, compact_location, load_location, make_reference,
    load_pinned_location, verify_append_transition,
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
        original = load_location(state[FIELD], lambda p: (ROOT / p).read_bytes())
        ref, raw = make_reference(original)
        store = {ref["archive_path"]: raw}
        simulated = dict(state)
        simulated[FIELD] = ref
        self.assertEqual(load_location(simulated[FIELD], store.__getitem__), original)
        self.assertLess(len(json.dumps(ref, ensure_ascii=False).encode("utf-8")),
                        len(original.encode("utf-8")))
        # A compatibility rollback restores the same semantic JSON object.
        simulated[FIELD] = load_location(simulated[FIELD], store.__getitem__)
        self.assertEqual(simulated, dict(state, **{FIELD: original}))
        self.assertEqual(path.read_bytes(), before)


    def test_exact_git_commit_archive_not_worktree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "--no-replace-objects", "-C", tmp, *args],
                                               stderr=subprocess.DEVNULL)
            git("init")
            git("config", "core.autocrlf", "true")
            (root / ".gitattributes").write_bytes((ROOT / ".gitattributes").read_bytes())
            ref, raw = make_reference("甲\r\n乙😀")
            path = root / ref["archive_path"]
            path.parent.mkdir(parents=True)
            path.write_bytes(raw)
            git("add", ".")
            git("-c", "user.name=CI", "-c", "user.email=ci@example.invalid", "commit", "-m", "archive")
            head = git("rev-parse", "HEAD").decode().strip()
            self.assertEqual(git("cat-file", "blob", f"{head}:{ref['archive_path']}"), raw)
            path.write_bytes(b"tampered working tree")
            self.assertEqual(load_pinned_location(ref, git, head), "甲\r\n乙😀")
            with self.assertRaises(ValueError):
                load_pinned_location(ref, git, "HEAD")
            git("add", ".")
            git("-c", "user.name=CI", "-c", "user.email=ci@example.invalid", "commit", "-m", "tamper")
            new_head = git("rev-parse", "HEAD").decode().strip()
            with self.assertRaises(ValueError):
                load_pinned_location(ref, git, new_head)

    def test_append_transition_rejects_loss_and_rewrite(self):
        old = "甲\n乙"
        ref, raw = make_reference(old)
        store = {ref["archive_path"]: raw}
        read = store.__getitem__
        self.assertEqual(verify_append_transition(old, ref, read, read), 0)
        newer = append_location(ref, "\n丙", read)
        self.assertEqual(verify_append_transition(ref, newer, read, read), 2)
        for invalid in ("甲", "壬\n乙", "乙\n甲"):
            with self.assertRaises(ValueError):
                verify_append_transition(ref, invalid, read, read)
