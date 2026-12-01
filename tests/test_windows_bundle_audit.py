import tempfile
import unittest
from pathlib import Path
from scripts.windows_bundle_audit import is_microsoft_runtime, native_inventory, REQUIRED


class WindowsBundleAuditTests(unittest.TestCase):
    def test_microsoft_runtime_detection(self):
        for name in ("api-ms-win-crt-runtime-l1-1-0.dll", "UCRTBASE.DLL",
                     "VCRUNTIME140.dll", "msvcp140.dll", "ext-ms-win-test.dll"):
            self.assertTrue(is_microsoft_runtime(name))
        for name in ("python311.dll", "libcrypto-3.dll", "tk86t.dll", "tcl86t.dll", "_tkinter.pyd"):
            self.assertFalse(is_microsoft_runtime(name))

    def test_native_inventory_rejects_extra_and_missing(self):
        with tempfile.TemporaryDirectory() as d:
            bundle = Path(d)
            for name in REQUIRED:
                (bundle / name).write_bytes(name.encode())
            self.assertEqual(len(native_inventory(bundle)), len(REQUIRED))
            extra = bundle / "unexpected.dll"
            extra.write_bytes(b"x")
            with self.assertRaisesRegex(ValueError, "Unreviewed DLL"):
                native_inventory(bundle)
            extra.unlink()
            runtime = bundle / "vcruntime140.dll"
            runtime.write_bytes(b"x")
            with self.assertRaisesRegex(ValueError, "must not be shipped"):
                native_inventory(bundle)
            runtime.unlink()
            (bundle / "python311.dll").unlink()
            with self.assertRaisesRegex(ValueError, "Missing required runtime"):
                native_inventory(bundle)
