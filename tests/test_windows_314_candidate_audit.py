import hashlib
import tempfile
import unittest
from pathlib import Path
from scripts.windows_314_candidate_audit import TCLTK_DLLS, REQUIRED, KNOWN, git_blob_id, tcltk_binary_check


class CandidateAuditTests(unittest.TestCase):
    def test_tcl9_windows_runtime_names(self):
        self.assertEqual(TCLTK_DLLS, {"tcl90.dll","tcl9tk90.dll","libtommath.dll","zlib1.dll"})
        self.assertTrue(TCLTK_DLLS <= REQUIRED and TCLTK_DLLS <= KNOWN)
        self.assertNotIn("tk90.dll", REQUIRED)

    def test_upstream_identity_and_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            p=root/"tcl90.dll"
            p.write_bytes(b"abc")
            # canonical Git blob header is NUL-terminated
            expected=hashlib.sha1(b"blob 3"+bytes([0])+b"abc",usedforsecurity=False).hexdigest()
            self.assertEqual(git_blob_id(p),expected)
            origin={"tcl90.dll":{"git_blob":expected,"bytes":3}}
            self.assertTrue(tcltk_binary_check(root,origin)[0]["matches_upstream"])
            p.write_bytes(b"xyz")
            self.assertFalse(tcltk_binary_check(root,origin)[0]["matches_upstream"])
            p.unlink()
            with self.assertRaises(ValueError):
                tcltk_binary_check(root,origin)

    def test_binary_distribution_notices_bound_to_source(self):
        import json
        from scripts.windows_314_candidate_audit import SOURCE
        origin = json.loads((SOURCE/"SOURCES.json").read_text(encoding="utf-8"))
        for name in ("Tcl-binary-license.terms", "Tk-binary-license.terms"):
            row = next(x for x in origin["sources"] if x["file"] == name)
            self.assertEqual(git_blob_id(SOURCE/name),row["git_blob"])
