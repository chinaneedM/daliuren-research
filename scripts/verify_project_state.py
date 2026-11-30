#!/usr/bin/env python3
"""Check state consistency. Limited chart-math tests run as a separate CI step."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "docs/PROJECT-CHARTER-R1.md",
    "docs/PROJECT-CONTINUITY-PROTOCOL-R1.md",
    "docs/RESEARCH-ROADMAP-R1.md", "docs/SOFTWARE-ARCHITECTURE-R1.md",
    "docs/DIGITAL-SOURCE-POLICY-R1.md",
    "docs/PROJECT-CURRENT-STATE-R1.json",
    "docs/SOURCE-REGISTRY-R1.json", "docs/OPEN-QUESTIONS-R1.json",
    "study/SESSION-TEMPLATE-R1.md"
]
STATE = "docs/PROJECT-CURRENT-STATE-R1.json"
ISSUES = "docs/OPEN-QUESTIONS-R1.json"
STUDY_METHOD = "docs/JOINT-STUDY-METHOD-R1.md"

def load(path):
    with (ROOT / path).open(encoding="utf-8") as stream:
        return json.load(stream)

def check_issues(state, issues):
    ids = [item["id"] for item in issues["entries"]]
    assert len(ids) == len(set(ids)), "Duplicate issue identifiers"
    opened = [item for item in issues["entries"] if item["status"] == "OPEN"]
    assert sorted(state["pending_issue_ids"]) == sorted(item["id"] for item in opened), (
        "Pending issue list is inconsistent"
    )
    return opened

def verify():
    missing = [name for name in REQUIRED if not (ROOT / name).is_file()]
    assert not missing, "Missing files: " + repr(missing)
    state = load(STATE)
    sources = load("docs/SOURCE-REGISTRY-R1.json")
    issues = load(ISSUES)
    assert state["repository"] == "chinaneedM/daliuren-research"
    assert state["default_branch"] == "main"
    assert "head_sha" not in state and "tree_sha" not in state
    for item in state["current_work_files"]:
        assert (ROOT / item).is_file(), "Missing work file: " + item
    check_issues(state, issues)
    sids = [item["id"] for item in sources["entries"]]
    assert len(sids) == len(set(sids)), "Duplicate source identifiers"
    assert all(not item["full_text_stored"] for item in sources["entries"]), (
        "Unexpected modern full text status; review rights and update this gate first"
    )
    print("PASS: foundational records and semantic handoff are internally consistent.")
    print("NOTE: Only limited plate/four-lesson tests run separately; no full chart or divination validation.")

def resume(head):
    assert re.fullmatch(r"[0-9a-f]{40}", head), "Use the full commit SHA identified on GitHub"

    def git(*args):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args])

    resolved, tree = git("rev-parse", f"{head}^{{commit}}", f"{head}^{{tree}}").decode().splitlines()
    assert resolved == head, "Expected a commit object"
    state = json.loads(git("cat-file", "blob", f"{head}:{STATE}"))
    opened = check_issues(state, json.loads(git("cat-file", "blob", f"{head}:{ISSUES}")))
    tracked = set(git("ls-tree", "-rz", "--name-only", tree).decode().split("\0"))
    required = set(REQUIRED) | {STUDY_METHOD, "docs/LONG-TERM-RESEARCH-VISION-R1.md"}
    work = state["current_work_files"]
    missing = sorted((required | set(work)) - tracked)
    assert not missing, "Missing pinned paths: " + ", ".join(missing[:10])

    work_unit = state["last_completed_work_unit"]
    session = re.match(r"STUDY-(\d+)(?:_|$)", work_unit)
    session_paths = [
        path for path in work
        if session and path.startswith(f"study/SESSION-{session[1]}-")
    ]
    progress = state["statuses"]["joint_study"].split("; ")
    sequential = next((tag for tag in reversed(progress) if tag.startswith("BOOK_SEQUENTIAL_")), None)
    review = next((tag for tag in reversed(progress) if tag.startswith("C3_CUMULATIVE_")), None)
    location = state["current_study_location"]
    plan = {
        "head": head, "tree": tree, "ci": "VERIFY_EXACT_HEAD_ON_GITHUB",
        "state_version": state["state_version"], "phase": state["phase"],
        "last_completed_work_unit": work_unit, "next_action": state["highest_priority_next_action"],
        "joint_reading": {"source": STUDY_METHOD, "sequential_marker": sequential},
        "assistant_review": {"source": STATE, "cumulative_original_reread_marker": review},
        "legacy_location_placeholder": isinstance(location, str) and location.startswith("[object Object]"),
        "work_files_checked": len(work), "current_session_paths": session_paths,
        "open_issue_count": len(opened),
        "p0": [{"id": item["id"], "title": item["title"]} for item in opened if item["priority"] == "P0"],
    }
    raw = (json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    assert len(raw) <= 12000, "Resume output exceeds budget; read the same blobs in bounded pages"
    print(raw.decode(), end="")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--resume-head", help="Read a compact research handoff from a pinned commit")
    args = parser.parse_args()
    if args.resume_head is None:
        verify()
    else:
        resume(args.resume_head)
