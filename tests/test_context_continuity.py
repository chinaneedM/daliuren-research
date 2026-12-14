import hashlib
import json
import unittest

from scripts.context_transition_r3 import verify_next
from scripts.verify_project_state import (ENTRY, POLICY_BLOB, ROOT, STATE, check_entry,
                                          project_next_action)


class ContinuityTests(unittest.TestCase):
    def test_adjacent_sessions_bind_all_history(self):
        first = "SESSION-2147：当前𠮷"
        tail = "SESSION-2146：前项\nSESSION-2145:再前\n原有NEXT完整保留：\n" + "旧\r\n" * 350
        shown, meta = project_next_action(first + "\n" + tail, "SESSION-2146-EXAMPLE")
        self.assertEqual(shown, first)
        self.assertEqual(meta["historical_tail_sha256"], hashlib.sha256(tail.encode()).hexdigest())
        self.assertEqual(meta["historical_tail_first_line"], 2)
        self.assertEqual(meta["omitted_codepoints"], len(tail) + 1)

    def test_ambiguous_never_selects_current(self):
        for second, done in [("SESSION-2146：前项", 2143), ("SESSION-2144：缺号", 2146),
                             ("SESSION-2147:重复", 2146), ("其他条件", 2146),
                             ("SESSION-2146：  ", 2146), ("SESSION-2148:倒序", 2146)]:
            with self.subTest(second=second, done=done):
                value = "SESSION-2147：当前\n" + second + "\n原有NEXT保留：\n" + "旧" * 900
                self.assertEqual(project_next_action(value, f"SESSION-{done}")[1]["mode"],
                                 "HEAD_TAIL_PREVIEW")
        no_tail = "SESSION-2147：当前\nSESSION-2146：" + "旧" * 900 + "\n原有NEXT保留：\n"
        self.assertEqual(project_next_action(no_tail)[1]["mode"], "HEAD_TAIL_PREVIEW")

    def test_actual_navigation_is_bound_to_session(self):
        state = json.loads((ROOT / STATE).read_bytes())
        value = state["highest_priority_next_action"]
        current, meta = project_next_action(value, state["last_completed_work_unit"])
        self.assertEqual(current, value.split("\n", 1)[0])
        self.assertEqual(meta["mode"], "ACTIVE_PREFIX_ONLY")
        self.assertEqual(meta["full_sha256"], hashlib.sha256(value.encode()).hexdigest())

    def test_transition_is_prepend_only(self):
        original = "上次\n原有NEXT完整保留：\n同名\n同名\n𠮷"
        verify_next(original, original)
        verify_next(original, "本次\n" + original)
        for invalid in (None, "", "本次" + original, original[:-1], original + "\n",
                        original.replace("同名\n", "", 1)):
            with self.assertRaises(ValueError):
                verify_next(original, invalid)

    def test_entry_gate(self):
        data = (ROOT / ENTRY).read_bytes()
        check_entry(data, POLICY_BLOB)
        for bad, blob in ((data, "0" * 40), (data + "甲".encode()*1400, POLICY_BLOB),
                          (data.replace(b"DALIUREN-RESUME-ENTRY-END", b""), POLICY_BLOB),
                          (data + b"\xff", POLICY_BLOB)):
            with self.assertRaises(ValueError):
                check_entry(bad, blob)
