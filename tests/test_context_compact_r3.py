import copy
import hashlib
import json
import unittest

from scripts.verify_project_state import STATE, ISSUES, canonical_sha256, compact_recovery_plan


def sample():
    return {"schema": "DALIUREN-CONTEXT-RECOVERY-R2", "authority": "DERIVED_ONLY",
            "current_instruction": "先核验本轮目标，未交付则继续。",
            "head": "1"*40, "tree": "2"*40, "ci": "VERIFY_EXACT_HEAD_ON_GITHUB",
            "bindings": {STATE: "3"*40, ISSUES: "4"*40, "archive": "5"*40},
            "state_version": "0.6.439", "phase": "research",
            "last_completed_work_unit": "SESSION-1", "current_session_paths": ["study/a.md"],
            "work_files_checked": 1, "open_issue_count": 2,
            "p0": [{"id": "A", "title": "甲"}, {"id": "B", "title": "乙"}],
            "next_action": "继续", "joint_reading": {"scope": "HISTORICAL"},
            "assistant_review": {"scope": "HISTORICAL"}, "legacy_location_placeholder": True,
            "current_progress_marker": "source marker"}


class ContextCompactR3Tests(unittest.TestCase):
    def test_exact_digests_and_p0(self):
        value = sample()
        report = compact_recovery_plan(value)
        self.assertEqual(report["full_receipt_sha256"], canonical_sha256(value))
        self.assertEqual(report["bindings_sha256"], canonical_sha256(value["bindings"]))
        self.assertEqual(report["p0"], value["p0"])
        self.assertEqual(report["current_instruction"], value["current_instruction"])
        self.assertEqual(report["next_full_sha256"], hashlib.sha256("继续".encode()).hexdigest())
        self.assertLessEqual(len(json.dumps(report, ensure_ascii=False, separators=(",", ":")))+1, 3000)
        changed = copy.deepcopy(value)
        changed["bindings"]["archive"] = "6"*40
        self.assertNotEqual(compact_recovery_plan(changed)["bindings_sha256"], report["bindings_sha256"])

    def test_preview_never_claimed_as_navigation(self):
        value = sample()
        value["next_action_projection"] = {"mode": "HEAD_TAIL_PREVIEW", "full_sha256": "a"*64}
        report = compact_recovery_plan(value)
        self.assertIsNone(report["next_navigation"])
        self.assertEqual(report["next_full_sha256"], "a"*64)

    def test_strict_active_and_history_digest(self):
        value = sample()
        value["next_action_projection"] = {"mode": "ACTIVE_PREFIX_ONLY", "full_sha256": "a"*64,
                                           "historical_tail_sha256": "b"*64}
        report = compact_recovery_plan(value)
        self.assertEqual(report["next_navigation"], "继续")
        self.assertEqual(report["next_history_sha256"], "b"*64)

    def test_missing_binding_and_overflow_fail(self):
        value = sample()
        del value["bindings"][STATE]
        with self.assertRaises(ValueError):
            compact_recovery_plan(value)
        value = sample()
        value["p0"][0]["title"] = "甲"*4000
        with self.assertRaises(ValueError):
            compact_recovery_plan(value)
