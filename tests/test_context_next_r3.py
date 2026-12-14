import unittest
from scripts.context_next_r3 import encoded, inventory, page, segment


class ContextNextR3Tests(unittest.TestCase):
    def test_historical_obligations_not_closed(self):
        value = "SESSION-1234：继续\n原有NEXT完整保留：\n" + "未决" * 500
        result = inventory(value)
        self.assertEqual(result["mode"], "ACTIVE_PREFIX_ONLY")
        self.assertEqual(result["unresolved_semantics"], "NOT_CLASSIFIED_OR_CLOSED")
        self.assertEqual(result["lines"], 3)

    def test_unknown_boundary_is_not_active(self):
        self.assertIsNone(inventory("甲" * 900)["active_navigation"])

    def test_locator_keeps_duplicate_and_empty_lines(self):
        value = "未决\n\n未决\n"
        self.assertEqual(page(value, query="未决")["matches"], 2)
        self.assertEqual([r["line"] for r in page(value)["records"]], [1,2,3,4])

    def test_exact_segments_roundtrip_with_controls(self):
        original = ("甲😀\x01\r" * 1000)
        offset, parts = 0, []
        while offset is not None:
            result = segment(original, 1, offset)
            self.assertLessEqual(len(encoded(result)), 3000)
            parts.append(result["text"])
            offset = result["next_offset"]
        self.assertEqual("".join(parts), original)

    def test_invalid_ranges(self):
        for func in (lambda: page("x", start=0), lambda: page("x", query=""),
                     lambda: segment("x", 0), lambda: segment("x", 1, 2)):
            with self.assertRaises(ValueError):
                func()
