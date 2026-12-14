"""Validate append-only improvement decisions and score observed, independent starts.

Only the reading application knows that a conversation is new. Never infer it
from a commit, a timestamp, a machine replay or a successful workflow.
"""
import json
import re

ID = re.compile(r"[a-z0-9][a-z0-9._-]{0,55}")
SHA = re.compile(r"[0-9a-f]{40}")
COMMON = {"kind", "id", "head"}
DECISION = COMMON | {
    "topic", "previous", "baseline", "problem", "trial", "before", "after", "evidence",
    "counterexample", "decision", "recheck", "rollback", "transfer"
}
OBSERVATION = COMMON | {
    "cohort", "fresh", "first_complete", "rounds", "triggered", "calls",
    "visible_chars", "overflow", "saved", "rework", "ci", "evidence"
}
PROFILE = {"model", "mode", "method", "workload", "scope"}
OBSERVATION_UPDATE = COMMON | {"sample", "previous", "fields", "evidence"}
FILLABLE = {"first_complete", "triggered", "rounds", "calls", "visible_chars", "overflow", "saved", "rework"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def matches(pattern, value):
    return isinstance(value, str) and bool(pattern.fullmatch(value))


def unique_keys(items):
    data = dict(items)
    require(len(data) == len(items), "duplicate JSON key")
    return data


def parse(raw):
    if not raw:
        return []
    require(raw.endswith(b"\n"), "incomplete last record")
    records = []
    for number, line in enumerate(raw[:-1].split(b"\n"), 1):
        try:
            row = json.loads(line.decode("utf-8"), object_pairs_hook=unique_keys)
            require(isinstance(row, dict), "record object expected")
            records.append(row)
        except (ValueError, RecursionError) as exc:
            raise ValueError(f"invalid review record {number}") from exc
    return records


def label(text):
    return isinstance(text, str) and 0 < len(text.strip()) <= 240 and "\n" not in text


def validate_decision(row, latest):
    require(set(row) == DECISION, "incomplete decision")
    topic = row["topic"]
    require(matches(ID, topic) and row["previous"] == latest.get(topic), "broken revision chain")
    require(matches(SHA, row["baseline"]), "missing baseline")
    require(row["decision"] in ("accept", "reject", "defer", "revert"), "unknown decision")
    for key in ("problem", "trial", "before", "after", "counterexample", "recheck", "rollback", "transfer"):
        require(label(row[key]), "missing or oversized " + key)
    evidence = row["evidence"]
    require(isinstance(evidence, list) and 1 <= len(evidence) <= 8, "missing evidence")
    require(all(label(p) and not p.startswith("/") and ".." not in p.split("/") for p in evidence),
            "invalid evidence path")
    require(len(evidence) == len(set(evidence)), "duplicate evidence")
    latest[topic] = row["id"]


def validate_observation(row):
    require(set(row) == OBSERVATION, "incomplete observation")
    require(row["fresh"] is True, "only one record per real new conversation")
    require(isinstance(row["cohort"], dict) and set(row["cohort"]) == PROFILE and
            all(matches(ID, x) for x in row["cohort"].values()), "invalid comparison profile")
    for key in ("first_complete", "triggered"):
        require(row[key] is None or type(row[key]) is bool, "invalid outcome")
    for key in ("rounds", "calls", "visible_chars", "overflow", "saved", "rework"):
        value = row[key]
        require(value is None or (type(value) is int and value >= 0), "invalid count")
    require(row["ci"] in ("success", "failed", "pending", "unknown"), "invalid CI observation")
    require(label(row["evidence"]), "evidence description required")
    if row["first_complete"] is False:
        require(row["rounds"] in (0, None), "inconsistent first turn")


def apply_observation_update(row, samples, revisions):
    require(set(row) == OBSERVATION_UPDATE, "invalid observation update")
    sample = row["sample"]
    require(matches(ID, sample) and sample in samples, "unknown observation sample")
    require(row["previous"] == revisions[sample], "stale observation revision")
    original = samples[sample]
    require(row["head"] == original["head"], "observation head changed")
    require(label(row["evidence"]), "observation update needs evidence")
    fields = row["fields"]
    require(type(fields) is dict and bool(fields) and fields.keys() <= FILLABLE,
            "invalid observation update fields")
    require(all(original[k] is None and v is not None for k, v in fields.items()),
            "only fill unknown observation fields")
    updated = dict(original, **fields)
    validate_observation(updated)
    samples[sample] = updated
    revisions[sample] = row["id"]


def validate(raw, previous=b"", paths=None):
    require(raw.startswith(previous), "review history rewritten")
    rows = parse(raw)
    old = len(parse(previous))
    seen, latest = set(), {}
    samples, revisions = {}, {}
    for i, row in enumerate(rows):
        require(matches(ID, row.get("id")) and row["id"] not in seen, "duplicate or missing record id")
        seen.add(row["id"])
        require(matches(SHA, row.get("head")), "exact observed commit required")
        if row.get("kind") == "decision":
            validate_decision(row, latest)
            if paths is not None and i >= old:
                require(set(row["evidence"]) <= paths, "new evidence path missing")
        elif row.get("kind") == "observation":
            validate_observation(row)
            samples[row["id"]] = row
            revisions[row["id"]] = row["id"]
        elif row.get("kind") == "observation_update":
            apply_observation_update(row, samples, revisions)
        else:
            raise ValueError("unknown record type")
        bounded(row)
    return rows


def observations(rows):
    by_sample, revisions = {}, {}
    for row in rows:
        if row["kind"] == "observation":
            by_sample[row["id"]] = row
            revisions[row["id"]] = row["id"]
        elif row["kind"] == "observation_update":
            apply_observation_update(row, by_sample, revisions)
    samples = list(by_sample.values())
    consecutive = []
    for row in reversed(samples):
        if row["cohort"] != samples[-1]["cohort"] or "unknown" in row["cohort"].values():
            break
        consecutive.append(row)
        if len(consecutive) == 3:
            break
    passed = [r for r in consecutive if r["first_complete"] is True and
              r["triggered"] is False and r["rounds"] is not None and r["rounds"] >= 3
              and r["overflow"] == 0 and r["ci"] == "success"]
    # A completed dialogue can reach a useful round count and eventually hit its
    # context limit. Keep this descriptive metric separate from clean acceptance.
    known_rounds = [r["rounds"] for r in consecutive if r["rounds"] is not None]
    return {"observed": len(samples), "latest_comparable": len(consecutive),
            "meeting_target": len(passed), "window_met": len(passed) == 3,
            "rounds_known": len(known_rounds),
            "reached_3": sum(n >= 3 for n in known_rounds),
            "reached_5": sum(n >= 5 for n in known_rounds),
            "reached_7": sum(n >= 7 for n in known_rounds),
            "last": samples[-1]["id"] if samples else None,
            "scope": "RECORDED_SESSIONS_ONLY"}


def bounded(value, maximum=3000):
    raw = json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    require(len(raw) + 1 <= maximum, "page too large")
    return raw
