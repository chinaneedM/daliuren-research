import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.context_location_ref_r3 import make_reference
from scripts.context_transition_r3 import FIELD, ROOT, STATE, verify_transition


class ContextTransitionR3Tests(unittest.TestCase):
    def test_real_git_transitions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                return subprocess.check_output(["git", "--no-replace-objects", "-C", tmp, *args],
                                               stderr=subprocess.DEVNULL)

            git("init")
            git("config", "core.autocrlf", "true")
            (root / ".gitattributes").write_bytes((ROOT / ".gitattributes").read_bytes())
            state_path = root / STATE
            state_path.parent.mkdir(parents=True)

            def commit(value, marker="unchanged"):
                state_path.write_bytes(json.dumps({FIELD: value, "marker": marker,
                                                   "highest_priority_next_action": "未结"},
                                                  ensure_ascii=False).encode("utf-8"))
                git("add", ".")
                git("-c", "user.name=CI", "-c", "user.email=ci@example.invalid",
                    "commit", "-m", "transition")
                return git("rev-parse", "HEAD").decode().strip()

            original = "甲\r\n乙😀"
            old = commit(original)
            ref, raw = make_reference(original)
            archive = root / ref["archive_path"]
            archive.parent.mkdir(parents=True)
            archive.write_bytes(raw)
            migrated = commit(ref)
            report = verify_transition(git, old, migrated)
            self.assertTrue(report["format_change"])
            self.assertEqual(report["appended_codepoints"], 0)

            updated = dict(ref, append_suffix="\n丙")
            appended = commit(updated)
            self.assertEqual(verify_transition(git, migrated, appended)["appended_codepoints"], 2)
            rolled_back = commit(original + "\n丙")
            self.assertTrue(verify_transition(git, appended, rolled_back)["format_change"])

            mixed = commit(updated, "unexpected change")
            with self.assertRaises(ValueError):
                verify_transition(git, rolled_back, mixed)
            rewritten = commit("甲")
            with self.assertRaises(ValueError):
                verify_transition(git, rolled_back, rewritten)
            with self.assertRaises(ValueError):
                verify_transition(git, "HEAD", rewritten)
