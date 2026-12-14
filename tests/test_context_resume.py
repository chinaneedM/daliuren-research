import json
import unittest
from io import BytesIO

from scripts.context_resume import SCHEMAS, compare, decode, extract
from scripts.verify_project_state import current_instruction, project_next_action

HEAD = "e" * 40


def line(schema):
    body = json.dumps({"schema": schema, "head": HEAD, "test": "𠮷"},
                      ensure_ascii=False, separators=(",", ":"))
    return b"2026-12-14T09:49:35.8420847Z " + body.encode() + b"\r\n"


class ResumeTests(unittest.TestCase):
    def test_single_display_accepts_reverse_order_and_ignores_job_noise(self):
        raw = b"\xef\xbb\xbf" + line(SCHEMAS[1]) + b"log" * 9000 + b"\n" + line(SCHEMAS[0])
        rows = extract(BytesIO(raw), HEAD)
        self.assertEqual(tuple(r["schema"] for r in rows), SCHEMAS)
        self.assertTrue(all(r["test"] == "𠮷" for r in rows))

    def test_refuse_missing_duplicated_stale_or_truncated_receipts(self):
        a, b = map(line, SCHEMAS)
        for raw in (a, b, a + b + a, a + b[:66], a + b.replace(HEAD.encode(), b"a"*40),
                    a + b.replace(b"COMPACT", b"UNKNOWN")):
            with self.assertRaises(ValueError):
                extract(BytesIO(raw), HEAD)

    def test_no_type_coercion_or_duplicate_keys(self):
        compare({"a": 0, "b": 1}, {"b": 1, "a": 0})
        with self.assertRaises(ValueError):
            compare({"a": True}, {"a": 1})
        for bad in (b'{"a":0,"a":1}', b'[]', b'{}' + b' '*12000):
            with self.assertRaises(ValueError):
                decode(bad)

    def test_current_direction_is_separate_from_research_navigation(self):
        snippet = "<!-- DALIUREN-ACTION -->\n实质暂停\n<!-- DALIUREN-ACTION-END -->\n"
        self.assertEqual(current_instruction((snippet + "历史决定").encode()), "实质暂停")
        for bad in (snippet * 2, "", snippet.replace("实质暂停", " "),
                    snippet.replace("实质暂停", "甲"*321), snippet.replace("实质暂停", "甲\n乙")):
            with self.assertRaises(ValueError):
                current_instruction(bad.encode())
        with self.assertRaises(ValueError):
            project_next_action(" ")
