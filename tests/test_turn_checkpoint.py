import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts.turn_checkpoint import check

ROOT = Path(__file__).resolve().parents[1]


def job(name, state="ready", **options):
    return {"id": name, "state": state, **options}


def plan(*tasks):
    return {"goal": "核对证据并验收", "tasks": list(tasks)}


class TurnCheckpointTests(unittest.TestCase):
    def test_saved_is_not_done_and_an_independent_path_exists(self):
        saved = job("first", "checking", evidence="submitted", results=["a"])
        dependent = job("second", after=["first"])
        p = plan(saved, dependent, job("independent"))
        r = check(p)
        self.assertEqual((r["action"], r["task"]), ("continue", "independent"))
        self.assertFalse(r["can_finish"])
        self.assertEqual((r["accepted_results"], r["pending_results"]), (0, 1))
        # An administrative action adds no units.
        p["tasks"][-1].update(state="accepted", evidence="verified")
        self.assertEqual(check(p)["action"], "verify")
        saved.update(state="accepted", evidence="checked")
        self.assertEqual(check(p)["task"], "second")
        dependent.update(state="accepted", evidence="separate result", results=["b"])
        self.assertTrue(check(p)["goal_met"])
        self.assertEqual(check(p)["accepted_results"], 2)

    def test_a_failed_gate_is_repaired_first(self):
        r = check(plan(job("independent"), job("fix", "repair", evidence="test failed")))
        self.assertEqual((r["action"], r["task"], r["can_finish"]), ("repair", "fix", False))

    def test_blocked_does_not_claim_goal_or_hide_fallback(self):
        a = job("first", "blocked", evidence="source unavailable after alternate checks")
        b = job("second", after=["first"])
        c = job("alternate")
        self.assertEqual(check(plan(a, b, c))["task"], "alternate")
        r = check(plan(a, b))
        self.assertEqual((r["action"], r["can_finish"], r["goal_met"]), ("blocked", True, False))
        self.assertEqual(r["open_tasks"], 2)

    def test_real_interrupt_only(self):
        p = plan(job("still pending"))
        for reason in ("user_stop", "observed_limit"):
            r = check(dict(p, interrupt={"reason": reason, "evidence": "test fixture"}))
            self.assertTrue(r["can_finish"])
            self.assertFalse(r["goal_met"])
        for reason in ("enough_minutes", "target_count", "first_commit", "ci_started", "unknown"):
            with self.assertRaises(ValueError):
                check(dict(p, interrupt={"reason": reason, "evidence": "test fixture"}))

    def test_reject_malformed_or_double_counted_work(self):
        done = job("a", "accepted", evidence="test", results=["unit"])
        for invalid in (plan(), plan(job("a", "blocked")), plan(job("a", "accepted")),
                        plan(job("a", results=["unit"])), plan(job("a"), job("a")),
                        plan(job("a", after=["a"])), plan(job("a", after=["missing"])),
                        plan(job("a"), job("b", "accepted", after=["a"], evidence="test")),
                        plan(done, job("b", "checking", evidence="test", results=["unit"]))):
            with self.assertRaises(ValueError):
                check(invalid)

    def test_cli_finish_rejects_stopping_at_an_arbitrary_count(self):
        p = plan(job("first", "accepted", evidence="test", results=[str(n) for n in range(30)]),
                 job("still in scope"))
        cmd = [sys.executable, "-m", "scripts.turn_checkpoint", "--finish"]
        result = subprocess.run(cmd, input=json.dumps(p), capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(json.loads(result.stdout)["task"], "still in scope")
        p["tasks"][-1].update(state="accepted", evidence="verified")
        result = subprocess.run(cmd, input=json.dumps(p), capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(result.returncode, 0)
        self.assertTrue(json.loads(result.stdout)["goal_met"])

    def test_replay_readiness_at_documented_batch_boundaries(self):
        # Historical records establish the handoffs. Availability in that old
        # conversation is explicitly a scenario assumption, not a measured result.
        for previous, following in [(1254, 1255), (1265, 1266)]:
            text = next((ROOT / "study").glob(f"SESSION-{previous}-*.md")).read_text(encoding="utf-8")
            self.assertIn("NEXT" + str(following), text)
            self.assertTrue(any((ROOT / "study").glob(f"SESSION-{following}-*.md")))
            first = job("first", "checking", evidence="submitted")
            second = job(str(following), after=["first"])
            self.assertEqual(check(plan(first, second))["action"], "verify")
            first.update(state="accepted", evidence="test acceptance")
            self.assertEqual(check(plan(first, second))["task"], str(following))
