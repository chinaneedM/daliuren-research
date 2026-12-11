"""Regression tests for lossless bounded NEXT display; no chart rules changed."""
import hashlib
import unittest
from scripts.verify_project_state import project_next_action

class NextProjectionTests(unittest.TestCase):
    def test_explicit_history_returns_complete_active_and_hashes(self):
        active = "SESSION-2011：继续未完成的来源核证，保留未决。"
        remainder = "原有NEXT完整保留：\nSESSION-2010：" + "旧义务😀" * 500
        value = active + "\n" + remainder
        shown, meta = project_next_action(value)
        self.assertEqual(shown, active)
        self.assertEqual(meta["mode"], "ACTIVE_PREFIX_ONLY")
        self.assertEqual(meta["full_codepoints"], len(value))
        self.assertEqual(meta["full_utf8_bytes"], len(value.encode("utf-8")))
        self.assertEqual(meta["full_sha256"], hashlib.sha256(value.encode("utf-8")).hexdigest())
        self.assertEqual(meta["historical_tail_sha256"], hashlib.sha256(remainder.encode("utf-8")).hexdigest())
        self.assertEqual(meta["historical_tail_first_line"], 2)
        self.assertEqual(meta["historical_tail_lines"], 2)
        self.assertEqual(meta["omitted_codepoints"], len(value) - len(active))

    def test_parenthesized_history_markers_are_losslessly_bounded(self):
        active = "SESSION-2015：继续核证。"
        for marker in ("原有NEXT保留：", "原有NEXT完整保留：",
                       "原有NEXT（完整）保留：", "原有NEXT(完整)保留:"):
            with self.subTest(marker=marker):
                tail = marker + "\n" + "历史义务𠮷" * 500
                value = active + "\n" + tail
                shown, meta = project_next_action(value)
                self.assertEqual(shown, active)
                self.assertEqual(meta["mode"], "ACTIVE_PREFIX_ONLY")
                self.assertEqual(meta["full_sha256"], hashlib.sha256(value.encode("utf-8")).hexdigest())
                self.assertEqual(meta["historical_tail_sha256"], hashlib.sha256(tail.encode("utf-8")).hexdigest())

    def test_no_explicit_separator_keeps_legacy_preview(self):
        value = "SESSION-2011：继续\n其他重要条款\n" + "义务" * 500
        shown, meta = project_next_action(value)
        self.assertEqual(meta["mode"], "HEAD_TAIL_PREVIEW")
        self.assertIn("PREVIEW ONLY", shown)
        self.assertTrue(shown.endswith(value[-480:]))

    def test_long_active_keeps_legacy_preview(self):
        value = "SESSION-2011：" + "甲" * 801 + "\n原有NEXT完整保留：\n旧义务"
        self.assertEqual(project_next_action(value)[1]["mode"], "HEAD_TAIL_PREVIEW")

    def test_short_next_is_unchanged(self):
        value = "SESSION-2011：继续"
        self.assertEqual(project_next_action(value), (value, None))

if __name__ == "__main__":
    unittest.main()
