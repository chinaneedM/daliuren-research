import json
import unittest
from unittest.mock import patch

from scripts import context_pre0213 as history


class Pre0213(unittest.TestCase):
    def test_type_preserving_pages(self):
        data = {"frontier": {"paragraph": "甲", "page": 12}, "page": 45, "nothing": None,
                "empty": "", "note": "𠮷\n\x01\"\\" * 2300, "confirmed": False}
        result = history.inventory("a"*40, data)
        self.assertEqual(result["scope"], "HISTORICAL_ONLY")
        self.assertLessEqual(result["max_page_chars"], 3000)
        self.assertGreater(result["pages"], len(data))
        for bad in (-1, True, 2):
            with self.assertRaises(ValueError):
                history.page("a"*40, "key", "", bad)

    def test_wrong_parent_source_digest_and_unrelated_prefix(self):
        prefix = "[object Object]\nSESSION-0213 测试"
        obj = {str(i): i for i in range(11)}
        head = "b" * 40

        def encoded(value):
            return json.dumps({history.FIELD: value}).encode()

        answers = {
            ("rev-parse", head + "^{commit}"): head.encode(),
            ("cat-file", "blob", head + ":" + history.STATE): encoded(prefix + "\n续"),
            ("rev-parse", history.AFTER + "^"): history.BEFORE.encode(),
            ("rev-parse", history.BEFORE + ":" + history.STATE): history.OLD_BLOB.encode(),
            ("rev-parse", history.AFTER + ":" + history.STATE): history.NEW_BLOB.encode(),
            ("cat-file", "blob", history.OLD_BLOB): encoded(obj),
            ("cat-file", "blob", history.NEW_BLOB): encoded(prefix),
        }
        with patch.object(history, "OBJECT_SHA256", history.digest(history.canonical(obj))):
            self.assertEqual(history.historical_location(head, lambda *args: answers[args]), obj)
            for key in list(answers)[1:]:
                changed = dict(answers)
                changed[key] = encoded("unrelated") if key[0] == "cat-file" else b"a"*40
                with self.subTest(key=key), self.assertRaises(ValueError):
                    history.historical_location(head, lambda *args: changed[args])
