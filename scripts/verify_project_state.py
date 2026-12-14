#!/usr/bin/env python3
"""Check state consistency. Deterministic chart tests run as a separate CI step."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

if __package__:
    from .context_location_ref_r3 import load_location, load_pinned_location
else:
    from context_location_ref_r3 import load_location, load_pinned_location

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
    load_location(state["current_study_location"], lambda path: (ROOT / path).read_bytes())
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
    print("NOTE: Deterministic chart tests run separately; no full chart or divination validation.")

def project_next_action(value):
    """Bound only the display projection; never modify authoritative state."""
    if not isinstance(value, str):
        raise ValueError("Next action must be text")
    if len(value) <= 800:
        return value, None
    # The explicit separator is a display boundary, not a resolution of old tasks.
    active, sep, remainder = value.partition("\n")
    marker, marker_sep, history = remainder.partition("\n")
    if (sep and marker_sep and history and len(active) <= 800
            and re.match(r"^SESSION-\d+[：:]", active)
            and re.fullmatch(r"原有NEXT(?:完整|（完整）|\(完整\))?保留[：:]", marker)):
        return (active,
                {"mode": "ACTIVE_PREFIX_ONLY", "canonical_path": STATE,
                 "field": "highest_priority_next_action",
                 "full_codepoints": len(value),
                 "full_utf8_bytes": len(value.encode("utf-8")),
                 "full_sha256": hashlib.sha256(value.encode("utf-8")).hexdigest(),
                 "head_codepoints": len(active), "tail_codepoints": 0,
                 "omitted_codepoints": len(value) - len(active),
                 "historical_tail_first_line": 2,
                 "historical_tail_lines": len(remainder.splitlines()),
                 "historical_tail_sha256": hashlib.sha256(remainder.encode("utf-8")).hexdigest(),
                 "warning": "PREVIEW ONLY: historical obligations retained; verify full field in tool layer"})
    return (value[:320] + "\n[... PREVIEW ONLY: read the exact canonical field ...]\n" + value[-480:],
            {"mode": "HEAD_TAIL_PREVIEW", "canonical_path": STATE,
             "field": "highest_priority_next_action", "full_codepoints": len(value),
             "full_utf8_bytes": len(value.encode("utf-8")),
             "full_sha256": hashlib.sha256(value.encode("utf-8")).hexdigest(),
             "head_codepoints": 320, "tail_codepoints": 480,
             "omitted_codepoints": len(value) - 800})


def current_session_paths(work_unit, work):
    session = re.match(r"(?:STUDY|SESSION)-(\d+)(?:[-_]|$)", work_unit)
    return [path for path in work
            if session and path.startswith(f"study/SESSION-{session[1]}-")]


def canonical_sha256(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def compact_recovery_plan(plan):
    """Derived presentation only; full R2 receipt is retained for verification."""
    if plan["schema"] != "DALIUREN-CONTEXT-RECOVERY-R2" or plan["authority"] != "DERIVED_ONLY":
        raise ValueError("unexpected recovery schema")
    bindings = plan["bindings"]
    if not isinstance(bindings, dict) or STATE not in bindings or ISSUES not in bindings:
        raise ValueError("missing required bindings")
    if any(not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha)
           for sha in bindings.values()):
        raise ValueError("invalid binding digest")
    projection = plan.get("next_action_projection")
    mode = projection["mode"] if projection else "FULL"
    if mode not in ("FULL", "ACTIVE_PREFIX_ONLY", "HEAD_TAIL_PREVIEW"):
        raise ValueError("unknown NEXT presentation")
    result = {
        "schema": "DALIUREN-CONTEXT-RECOVERY-R3-COMPACT",
        "authority": "DERIVED_ONLY", "head": plan["head"], "tree": plan["tree"],
        "ci": plan["ci"], "full_receipt_sha256": canonical_sha256(plan),
        "bindings_sha256": canonical_sha256(bindings), "binding_count": len(bindings),
        "state_blob": bindings[STATE], "issues_blob": bindings[ISSUES],
        "state_version": plan["state_version"], "phase": plan["phase"],
        "last_completed_work_unit": plan["last_completed_work_unit"],
        "current_session_paths": plan["current_session_paths"],
        "work_files_checked": plan["work_files_checked"],
        "open_issue_count": plan["open_issue_count"], "p0": plan["p0"],
        "next_mode": mode,
        "next_navigation": plan["next_action"] if mode != "HEAD_TAIL_PREVIEW" else None,
        "next_full_sha256": projection["full_sha256"] if projection else
            hashlib.sha256(plan["next_action"].encode("utf-8")).hexdigest(),
        "next_history_sha256": projection.get("historical_tail_sha256") if projection else None,
        "joint_reading": plan["joint_reading"], "assistant_review": plan["assistant_review"],
        "legacy_location_placeholder": plan["legacy_location_placeholder"],
        "omitted_detail": "VERIFY_FULL_R2_RECEIPT_AND_RELEVANT_HISTORICAL_OBLIGATIONS",
    }
    raw = json.dumps(result, ensure_ascii=False, separators=(",", ":"))
    if len(raw) + 1 > 3000:
        raise ValueError("compact recovery exceeds budget; use exact full receipt with bounded projection")
    return result


def resume(head, compact=False):
    assert re.fullmatch(r"[0-9a-f]{40}", head), "Use the full commit SHA identified on GitHub"

    def git(*args):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args])

    resolved, tree = git("rev-parse", f"{head}^{{commit}}", f"{head}^{{tree}}").decode().splitlines()
    assert resolved == head, "Expected a commit object"
    state = json.loads(git("cat-file", "blob", f"{head}:{STATE}"))
    opened = check_issues(state, json.loads(git("cat-file", "blob", f"{head}:{ISSUES}")))
    tracked = set(git("ls-tree", "-rz", "--name-only", tree).decode().split("\0"))
    required = set(REQUIRED) | {STUDY_METHOD, "docs/LONG-TERM-RESEARCH-VISION-R1.md",
                                "docs/PROJECT-CONTINUITY-PROTOCOL-R2.md"}
    work = state["current_work_files"]
    missing = sorted((required | set(work)) - tracked)
    assert not missing, "Missing pinned paths: " + ", ".join(missing[:10])

    work_unit = state["last_completed_work_unit"]
    session_paths = current_session_paths(work_unit, work)
    if re.match(r"(?:STUDY|SESSION)-\d+(?:[-_]|$)", work_unit):
        assert session_paths, "Current numbered session has no matching path"
    next_action, next_projection = project_next_action(state["highest_priority_next_action"])
    progress = state["statuses"]["joint_study"].split("; ")
    sequential = next((tag for tag in reversed(progress) if tag.startswith("BOOK_SEQUENTIAL_")), None)
    review = next((tag for tag in reversed(progress) if tag.startswith("C3_CUMULATIVE_")), None)
    stored_location = state["current_study_location"]
    location = load_pinned_location(stored_location, git, head)
    location_paths = {stored_location["archive_path"]} if isinstance(stored_location, dict) else set()
    assert location_paths <= tracked, "Missing pinned location archive"
    binding_paths = sorted(required | {STATE, ISSUES} | set(session_paths) | location_paths)
    bindings = {path: git("rev-parse", f"{head}:{path}").decode().strip()
                for path in binding_paths}
    plan = {
        "schema": "DALIUREN-CONTEXT-RECOVERY-R2",
        "authority": "DERIVED_ONLY",
        "head": head, "tree": tree, "ci": "VERIFY_EXACT_HEAD_ON_GITHUB",
        "bindings": bindings,
        "state_version": state["state_version"], "phase": state["phase"],
        "last_completed_work_unit": work_unit, "next_action": next_action,
        "current_progress_marker": progress[-1] if progress else None,
        "joint_reading": {"source": STUDY_METHOD, "historical_book_sequential_marker": sequential,
                          "scope": "HISTORICAL_MARKER_NOT_CURRENT_BOOK_CURSOR"},
        "assistant_review": {"source": STATE, "historical_cumulative_original_reread_marker": review,
                             "scope": "HISTORICAL_MARKER_NOT_CURRENT_BOOK_CURSOR"},
        "legacy_location_placeholder": isinstance(location, str) and location.startswith("[object Object]"),
        "work_files_checked": len(work), "current_session_paths": session_paths,
        "open_issue_count": len(opened),
        "p0": [{"id": item["id"], "title": item["title"]} for item in opened if item["priority"] == "P0"],
    }
    if next_projection is not None:
        plan["next_action_projection"] = next_projection
    if compact:
        plan = compact_recovery_plan(plan)
    raw = (json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    assert len(raw) <= 12000, "Resume output exceeds budget; read the same blobs in bounded pages"
    print(raw.decode(), end="")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--resume-head", help="Read a compact research handoff from a pinned commit")
    parser.add_argument("--compact", action="store_true", help="Emit derived R3 compact receipt")
    args = parser.parse_args()
    if args.resume_head is None:
        if args.compact:
            parser.error("--compact requires --resume-head")
        verify()
    else:
        resume(args.resume_head, compact=args.compact)
