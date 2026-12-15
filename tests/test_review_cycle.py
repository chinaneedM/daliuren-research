import unittest

from scripts.context_review import RECORDS, ROOT, REJECTED_BASE, alerts, repair_rejected_base
from scripts.review_cycle import bounded, observations, parse, validate


def sample(n, **changes):
    row = dict(kind="observation", id=f"synthetic-{n}", head="a" * 40, fresh=True,
               cohort={"model": "test", "mode": "work", "method": "r3", "workload": "lookup",
                       "scope": "internal"},
               first_complete=True, rounds=3, triggered=False, calls=3, visible_chars=1500,
               overflow=0, saved=1, rework=0, ci="success", evidence="SYNTHETIC TEST ONLY")
    row.update(changes)
    return row


def records(*rows):
    return b"".join((bounded(r) + "\n").encode() for r in rows)


class ReviewCycleTests(unittest.TestCase):
    def setUp(self):
        self.initial = parse((ROOT / RECORDS).read_bytes())[0]

    def test_exact_rejected_observation_repair(self):
        original = b'{"kind":"observation","id":"dlr-20261215-chat-04","saved":true}\n'
        prefix = records(self.initial)
        old = prefix + original
        fixed = prefix + original.replace(b'"saved":true', b'"saved":1')
        self.assertEqual(repair_rejected_base(REJECTED_BASE, old, fixed, original), fixed)
        for base, new, archived in [
            ("a" * 40, fixed, original),
            (REJECTED_BASE, fixed + original, original),
            (REJECTED_BASE, fixed.replace(b'"saved":1', b'"saved":2'), original),
            (REJECTED_BASE, fixed[1:], original),
            (REJECTED_BASE, fixed, b"wrong"),
        ]:
            with self.assertRaises(ValueError):
                repair_rejected_base(base, old, new, archived)
        with self.assertRaises(ValueError):
            validate(records(sample(7, saved=True)))

    def test_history_and_distinct_topics(self):
        old = records(self.initial)
        new = dict(self.initial, id="replacement", previous=self.initial["id"], decision="revert")
        self.assertEqual(len(validate(old + records(new), old)), 2)
        for bad in (records(new), old + old, old[:-1], old + records(dict(new, previous=None))):
            with self.assertRaises(ValueError):
                validate(bad, old)

    def test_evidence_and_counterexample_required(self):
        for key, value in (("head", "main"), ("counterexample", ""), ("after", " "),
                           ("evidence", ["../file"]), ("evidence", []), ("decision", "done")):
            with self.assertRaises(ValueError):
                validate(records(dict(self.initial, **{key: value})))
        with self.assertRaises(ValueError):
            validate(records(self.initial), paths=set())
        with self.assertRaises(ValueError):
            parse(b'{"id":"a","id":"b"}\n')

    def test_observation_window_is_consecutive(self):
        rows = validate(records(*[sample(i) for i in range(3)]))
        self.assertTrue(observations(rows)["window_met"])
        self.assertFalse(observations(rows[:2])["window_met"])
        self.assertFalse(observations([self.initial])["window_met"])
        for change in ({"triggered": True}, {"triggered": None}, {"first_complete": None},
                       {"rounds": None}, {"rounds": 2}, {"overflow": 1}, {"overflow": None},
                       {"ci": "pending"}, {"ci": "failed"}):
            with self.subTest(**change):
                self.assertFalse(observations(rows + [sample(4, **change)])["window_met"])
        for field in ("mode", "workload", "model", "method", "scope"):
            other = sample(4)
            other["cohort"][field] = "different"
            self.assertEqual(observations(rows + [other])["latest_comparable"], 1)
            other["cohort"][field] = "unknown"
            self.assertEqual(observations(rows + [other])["latest_comparable"], 0)

    def test_duplicate_and_continuation_are_ineligible(self):
        for invalid in (records(sample(1), sample(1)), records(sample(1, fresh=False)),
                        records(sample(2, rounds=True)), records(sample(1, calls=-1)),
                        records(sample(1, first_complete=False)), records(sample(1, arbitrary="value"))):
            with self.assertRaises(ValueError):
                validate(invalid)

    def test_late_observation_fills_keep_original_order_and_count(self):
        first = sample(1, rounds=None, triggered=None)
        update = dict(kind="observation_update", id="fill-1", head=first["head"],
                      sample=first["id"], previous=first["id"],
                      fields={"rounds": 4, "triggered": False}, evidence="SYNTHETIC TEST ONLY")
        old = records(first, sample(2), sample(3))
        self.assertFalse(observations(validate(old))["window_met"])
        rows = validate(old + records(update), old)
        scored = observations(rows)
        self.assertEqual(scored["observed"], 3)
        self.assertEqual(scored["last"], "synthetic-3")
        self.assertTrue(scored["window_met"])
        self.assertIsNone(rows[0]["rounds"])

    def test_late_observation_fill_cannot_rewrite_or_fabricate_sample(self):
        first = sample(1, rounds=None, triggered=None)
        base = records(first)
        update = dict(kind="observation_update", id="fill-1", head=first["head"],
                      sample=first["id"], previous=first["id"],
                      fields={"rounds": 4}, evidence="SYNTHETIC TEST ONLY")
        for change in ({"sample": "absent"}, {"previous": "absent"}, {"head": "b" * 40},
                       {"fields": {"overflow": 1}}, {"fields": {"rounds": None}},
                       {"fields": {"rounds": True}}, {"fields": {"ci": "success"}},
                       {"fields": {"rounds": 4, "cohort": {}}}, {"fields": {}},
                       {"evidence": ""}):
            with self.subTest(**change), self.assertRaises(ValueError):
                validate(base + records(dict(update, **change)), base)
        after = base + records(update)
        follow = dict(update, id="fill-2", previous="fill-1", fields={"triggered": True})
        rows = validate(after + records(follow), after)
        self.assertEqual(observations(rows)["observed"], 1)
        self.assertEqual(observations(rows)["meeting_target"], 0)
        with self.assertRaises(ValueError):
            validate(after + records(dict(follow, previous=first["id"])), after)
        with self.assertRaises(ValueError):
            validate(after + records(dict(follow, fields={"rounds": 5})), after)

    def test_round_reach_is_distinct_from_clean_acceptance(self):
        rows = validate(records(sample(1, rounds=7, triggered=True),
                                sample(2, rounds=5, overflow=1),
                                sample(3, rounds=None, triggered=None)))
        result = observations(rows)
        self.assertEqual(result["rounds_known"], 2)
        self.assertEqual(result["reached_3"], 2)
        self.assertEqual(result["reached_5"], 2)
        self.assertEqual(result["reached_7"], 1)
        self.assertEqual(result["meeting_target"], 0)
        self.assertFalse(result["window_met"])
        other = sample(4, rounds=7)
        other["cohort"]["mode"] = "different"
        result = observations(validate(records(*rows, other)))
        self.assertEqual(result["rounds_known"], 1)
        self.assertEqual(result["reached_7"], 1)

    def test_soft_growth_and_hard_budget(self):
        self.assertEqual(alerts({"size": 124}, {"size": 100}), [])
        self.assertEqual(alerts({"size": 125}, {"size": 100}), ["size"])
        with self.assertRaises(ValueError):
            alerts({"size": 8}, {"other": 100})
        with self.assertRaises(ValueError):
            bounded({"large": "𠮷" * 3000})
