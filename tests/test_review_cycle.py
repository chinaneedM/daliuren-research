import unittest

from scripts.context_review import RECORDS, ROOT, alerts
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

    def test_soft_growth_and_hard_budget(self):
        self.assertEqual(alerts({"size": 124}, {"size": 100}), [])
        self.assertEqual(alerts({"size": 125}, {"size": 100}), ["size"])
        with self.assertRaises(ValueError):
            alerts({"size": 8}, {"other": 100})
        with self.assertRaises(ValueError):
            bounded({"large": "𠮷" * 3000})
