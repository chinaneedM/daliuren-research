"""Verify lossless location history across exact old/new Git commits.

An endpoint gate; it does not assert that every intermediate commit is valid.
Format changes must be isolated storage-only transitions.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

from scripts.context_location_ref_r3 import load_pinned_location

ROOT = Path(__file__).resolve().parents[1]
STATE = "docs/PROJECT-CURRENT-STATE-R1.json"
FIELD = "current_study_location"
NEXT = "highest_priority_next_action"


def verify_next(old, new):
    """An ordinary update may prepend whole lines only, keeping every prior byte."""
    if not all(isinstance(x, str) and x.strip() for x in (old, new)):
        raise ValueError("missing NEXT history")
    if old != new and not new.endswith("\n" + old):
        raise ValueError("NEXT history changed or removed")


def read_state(git, head):
    if not isinstance(head, str) or not re.fullmatch(r"[0-9a-f]{40}", head):
        raise ValueError("full commit SHA required")
    if git("rev-parse", f"{head}^{{commit}}").decode().strip() != head:
        raise ValueError("expected exact commit")
    return json.loads(git("cat-file", "blob", f"{head}:{STATE}"))


def verify_transition(git, old_head, new_head):
    old, new = read_state(git, old_head), read_state(git, new_head)
    verify_next(old.get(NEXT), new.get(NEXT))
    before = load_pinned_location(old[FIELD], git, old_head)
    after = load_pinned_location(new[FIELD], git, new_head)
    if not after.startswith(before):
        raise ValueError("location history changed or removed")
    changed_format = type(old[FIELD]) is not type(new[FIELD])
    if changed_format:
        if before != after or {k: v for k, v in old.items() if k != FIELD} != {
                k: v for k, v in new.items() if k != FIELD}:
            raise ValueError("format migration/rollback must be isolated and lossless")
    return {"schema": "R3-LOCATION-TRANSITION-V1", "old_head": old_head,
            "new_head": new_head, "format_change": changed_format,
            "appended_codepoints": len(after) - len(before),
            "next_prepended_codepoints": len(new[NEXT]) - len(old[NEXT]),
            "result": "PASS", "scope": "ENDPOINT_LOCATION_AND_NEXT_HISTORY"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--old-head", required=True)
    parser.add_argument("--new-head", required=True)
    args = parser.parse_args()

    def git(*argv):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *argv])

    print(json.dumps(verify_transition(git, args.old_head, args.new_head),
                     ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
