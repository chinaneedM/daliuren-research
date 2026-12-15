"""Check decisions and observations from a pinned tree. Size alerts never erase evidence."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from scripts.review_cycle import SHA, bounded, matches, observations, require, validate
from scripts.verify_project_state import ENTRY, ROOT, STATE

RECORDS = "docs/continuity/review-r3.jsonl"
LIMITS = "docs/continuity/checkpoint-r3.json"
REJECTED_BASE = "b71e99fe6837dcdea0e295754afa2ee74b668638"
REJECTED_ROW = "docs/continuity/repairs/20261215-chat-04-rejected-row.jsonl"


def repair_rejected_base(base, old, raw, archived):
    """One exact failed transition only; keep all previously accepted bytes."""
    require(base == REJECTED_BASE, "not the rejected base")
    require(old.endswith(b"\n"), "incomplete rejected record")
    prefix, line = old[:-1].rsplit(b"\n", 1)
    require(archived == line + b"\n", "rejected original must be archived verbatim")
    row = json.loads(line)
    require(row["id"] == "dlr-20261215-chat-04" and row["kind"] == "observation"
            and row["saved"] is True and line.count(b'"saved":true') == 1,
            "unexpected rejected row")
    corrected = prefix + b"\n" + line.replace(b'"saved":true', b'"saved":1') + b"\n"
    require(raw == corrected, "only the rejected saved count may change")
    return corrected


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args],
                                   stderr=subprocess.PIPE)


def tree(head):
    require(matches(SHA, head) and git("rev-parse", head + "^{commit}").decode().strip() == head,
            "expected commit")
    blobs = {}
    for row in git("ls-tree", "-rz", head).split(b"\0"):
        if row:
            meta, name = row.split(b"\t", 1)
            mode, kind, oid = meta.decode().split()
            if mode in ("100644", "100755") and kind == "blob":
                blobs[name.decode()] = oid
    return blobs


def read(blobs, path):
    return git("cat-file", "blob", blobs[path])


def measure(blobs, compact):
    state = read(blobs, STATE)
    nxt = json.loads(state)["highest_priority_next_action"]
    return {"entry_bytes": len(read(blobs, ENTRY)), "state_bytes": len(state),
            "next_bytes": len(nxt.encode("utf-8")), "compact_chars": len(bounded(compact)) + 1}


def alerts(current, reference):
    require(set(reference) == set(current) and all(type(v) is int and v > 0 for v in reference.values()),
            "invalid review baseline")
    return [key for key, value in current.items() if value * 4 >= reference[key] * 5]


def load(head, base=None, draft=b""):
    blobs = tree(head)
    old = b""
    if base:
        before = tree(base)
        if RECORDS in before:
            old = read(before, RECORDS)
    raw = read(blobs, RECORDS)
    # On first admission require real evidence paths. Later moves do not invalidate history.
    if base == REJECTED_BASE:
        old = repair_rejected_base(base, old, raw, read(blobs, REJECTED_ROW))
    rows = validate(raw + draft, old if base else raw, set(blobs))
    require(bool(rows), "empty review history")
    if base and LIMITS in before and blobs[LIMITS] != before[LIMITS]:
        revisions = validate(raw, old)[len(validate(old)):]
        checkpoint = json.loads(read(blobs, LIMITS))
        require(any(r["kind"] == "decision" and r["id"] == checkpoint["decision"] and
                    r["decision"] == "accept" for r in revisions), "rebaseline requires new decision")
    return blobs, rows


def indicators(blobs, rows, compact):
    checkpoint = json.loads(read(blobs, LIMITS))
    approved = {r["id"]: r for r in rows if r["kind"] == "decision" and r["decision"] == "accept"}
    anchor = approved[checkpoint["decision"]]
    require(checkpoint["measured_head"] == anchor["head"], "checkpoint is not bound to the experiment")
    current = measure(blobs, compact)
    last = next(r for r in reversed(rows) if r["kind"] == "decision")
    return {"last_decision": last["id"], "topic": last["topic"], "outcome": last["decision"],
            "growth_review": alerts(current, checkpoint["measurements"]),
            "chat": observations(rows)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--head", required=True)
    parser.add_argument("--base", help="compare with the prior published commit")
    parser.add_argument("--draft", type=Path, help="validate proposed JSONL without recording or scoring it")
    parser.add_argument("--id", help="inspect one record")
    args = parser.parse_args()
    if args.draft:
        proposed = args.draft.read_bytes()
        require(bool(proposed), "empty draft")
        load(args.head, args.base, proposed)
        print("DRAFT_VALID_NOT_RECORDED")
        return
    blobs, rows = load(args.head, args.base)
    if args.id:
        row = next((r for r in rows if r["id"] == args.id), None)
        require(row is not None, "unknown record")
        print(bounded(row))
        return
    raw = subprocess.check_output([sys.executable, "scripts/verify_project_state.py",
                                   "--resume-head", args.head, "--compact"], cwd=ROOT,
                                  stderr=subprocess.PIPE)
    compact = json.loads(raw)
    result = indicators(blobs, rows, compact)
    print(bounded(dict(result, head=args.head, measurements=measure(blobs, compact),
                       checked_append=bool(args.base), records=len(rows))))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        sys.exit("REVIEW_UNVERIFIED " + type(exc).__name__ +
                 (": " + str(exc)[:100] if type(exc) is ValueError else ""))
