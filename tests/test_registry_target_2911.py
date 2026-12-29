import json
import unittest
from pathlib import Path
from runpy import run_path
M=run_path(str(Path(__file__).parents[1]/"study/research/registry-target-2911-r1.py"))
class RegistryTarget2911(unittest.TestCase):
    def test_target_binding_receipt(self):
        out=M["inspect"]()
        self.assertEqual(out["witness"]["id"],"DLR-WIT-2838")
        self.assertEqual(out["witness"]["related_source"],"DLR-SRC-0750")
        self.assertEqual(out["witness"]["url"],"https://libokang.com/zh-hant/classics/liuren/the-oar-across-the-river-in-liuren/")
        self.assertTrue(any(s["id"]==out["witness"]["related_source"] for s in out["sources"]))
        self.assertTrue(any(s["id"]=="DLR-SRC-0750" for s in out["sources"]))
        payload=json.dumps(out,ensure_ascii=True,separators=(",",":"))
        self.assertTrue(payload.isascii())
        self.assertEqual(json.loads(payload),out)
        print("DLR-TARGET-BINDING-2911 "+payload)
