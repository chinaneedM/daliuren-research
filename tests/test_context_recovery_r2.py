import hashlib
import unittest

from scripts.verify_project_state import current_session_paths, project_next_action


class ContextRecoveryTests(unittest.TestCase):
    def test_short_action_is_unchanged(self):
        action = "甲" * 800
        self.assertEqual(project_next_action(action), (action, None))

    def test_long_unicode_action_is_explicit_preview(self):
        action = "甲" * 320 + "中𠮷" * 101 + "乙" * 480
        preview, meta = project_next_action(action)
        self.assertTrue(preview.startswith("甲" * 320))
        self.assertTrue(preview.endswith("乙" * 480))
        self.assertIn("PREVIEW ONLY", preview)
        self.assertEqual(meta["full_codepoints"], len(action))
        self.assertEqual(meta["full_utf8_bytes"], len(action.encode("utf-8")))
        self.assertEqual(meta["full_sha256"], hashlib.sha256(action.encode("utf-8")).hexdigest())
        self.assertEqual(meta["omitted_codepoints"], len(action) - 800)
        self.assertEqual(meta["field"], "highest_priority_next_action")

    def test_numbered_session_path(self):
        path = "study/SESSION-0863-GUIDE-WHOLE-BOOK-SCOPE-AUDIT-AND-VOL5-ROUTE-R1.md"
        work = ["study/SESSION-08630-not-current.md", path, "study/SESSION-0862-other.md"]
        self.assertEqual(current_session_paths("SESSION-0863-GUIDE-TEST-R1", work), [path])
        self.assertEqual(current_session_paths("STUDY-0863_TEST", work), [path])
        self.assertEqual(current_session_paths("STUDY-0863", work), [path])
        self.assertEqual(current_session_paths("software-other", work), [])
