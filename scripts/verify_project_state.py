#!/usr/bin/env python3
"""Check state consistency. Deterministic chart tests run as a separate CI step."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

if __package__:
    from .context_location_ref_r3 import load_location, load_pinned_location
    from .registry_compat import load_pinned
    from .registry_transition import load_workspace_verified
    from .recovery_receipt_transport import encode_receipt
else:
    from context_location_ref_r3 import load_location, load_pinned_location
    from registry_compat import load_pinned
    from registry_transition import load_workspace_verified
    from recovery_receipt_transport import encode_receipt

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
ENTRY = "docs/PROJECT-CONTINUITY-PROTOCOL-R1.md"
POLICY = "docs/PROJECT-CONTINUITY-PROTOCOL-R1-FULL-20261214.md"
POLICY_BLOB = "e8e66a4762ebbe4ae179053e6af60f646afece1f"
GOVERNANCE = {POLICY, "docs/PROJECT-WORK-PACKAGE-EXECUTION-R1.md",
              "docs/CROSS-PROJECT-CONTEXT-GOVERNANCE-R3.md",
              "docs/CONTEXT-ARCHIVE-R3-PILOT.md", "docs/continuity/review-r3.jsonl",
              "docs/continuity/checkpoint-r3.json"}


def current_instruction(raw):
    lines = raw.decode("utf-8").splitlines()
    start, end = "<!-- DALIUREN-ACTION -->", "<!-- DALIUREN-ACTION-END -->"
    if lines.count(start) != 1 or lines.count(end) != 1:
        raise ValueError("missing or ambiguous current instruction")
    current = lines[lines.index(start)+1:lines.index(end)]
    if len(current) != 1 or not current[0].strip() or len(current[0]) > 320:
        raise ValueError("invalid current instruction")
    return current[0]


def check_entry(raw, archive_blob):
    if len(raw) > 4096 or archive_blob != POLICY_BLOB:
        raise ValueError("review entry size or policy archive identity")
    instruction = current_instruction(raw)
    entry = raw.decode("utf-8")
    for mark in ("DALIUREN-RESUME-ENTRY-END", "PROJECT-CONTINUITY-PROTOCOL-R1.md",
                 *(Path(p).name for p in GOVERNANCE if p.endswith(".md"))):
        if mark not in entry:
            raise ValueError("entry lacks " + mark)
    return instruction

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
    sources = load_workspace_verified(ROOT)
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

def navigation_boundary(active, remainder, work_unit):
    """Recognise a marked history, including the inherited adjacent SESSION layout."""
    first = re.fullmatch(r"SESSION-([0-9]{1,9})[：:](.+)", active)
    if not first or not first[2].strip() or len(active) > 800:
        return False
    number = int(first[1])
    if work_unit is not None:
        done = re.match(r"(?:STUDY|SESSION)-([0-9]{1,9})(?:[-_]|$)", work_unit)
        if not done or int(done[1]) + 1 != number:
            return False
    # The entire remainder (including prior sessions) stays in the tail hash.
    lines = remainder.split("\n")
    for index, line in enumerate(lines):
        if re.fullmatch(r"原有NEXT(?:完整|（完整）|\(完整\))?保留[：:]", line):
            return any(item.strip() for item in lines[index + 1:])
        prior = re.fullmatch(r"SESSION-([0-9]{1,9})[：:](.+)", line)
        if not prior or not prior[2].strip() or int(prior[1]) != number - 1:
            return False
        number -= 1
    return False


def project_next_action(value, work_unit=None):
    """Bound only the display projection; never modify authoritative state."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Next action must be nonempty text")
    if len(value) <= 800:
        return value, None
    # The explicit separator is a display boundary, not a resolution of old tasks.
    active, sep, remainder = value.partition("\n")
    if sep and navigation_boundary(active, remainder, work_unit):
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
        "current_instruction": plan["current_instruction"],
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
    if not __debug__:
        raise RuntimeError("run without -O to retain validation")
    assert re.fullmatch(r"[0-9a-f]{40}", head), "Use the full commit SHA identified on GitHub"

    def git(*args):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *args])

    resolved, tree = git("rev-parse", f"{head}^{{commit}}", f"{head}^{{tree}}").decode().splitlines()
    assert resolved == head, "Expected a commit object"
    state = json.loads(git("cat-file", "blob", f"{head}:{STATE}"))
    opened = check_issues(state, json.loads(git("cat-file", "blob", f"{head}:{ISSUES}")))
    tracked = {}
    for record in git("ls-tree", "-rz", tree).decode().split("\0"):
        if not record:
            continue
        metadata, path = record.split("\t", 1)
        mode, kind, oid = metadata.split()
        if mode in ("100644", "100755") and kind == "blob":
            tracked[path] = oid
    required = set(REQUIRED) | GOVERNANCE | {STUDY_METHOD, "docs/LONG-TERM-RESEARCH-VISION-R1.md",
                                "docs/PROJECT-CONTINUITY-PROTOCOL-R2.md"}
    work = state["current_work_files"]
    assert isinstance(work, list) and len(set(work)) == len(work), "Invalid work inventory"
    missing = sorted((required | set(work)) - tracked.keys())
    assert not missing, "Missing pinned paths: " + ", ".join(missing[:10])
    instruction = check_entry(git("cat-file", "blob", tracked[ENTRY]), tracked[POLICY])

    work_unit = state["last_completed_work_unit"]
    session_paths = current_session_paths(work_unit, work)
    if re.match(r"(?:STUDY|SESSION)-\d+(?:[-_]|$)", work_unit):
        assert session_paths, "Current numbered session has no matching path"
    next_action, next_projection = project_next_action(state["highest_priority_next_action"], work_unit)
    progress = state["statuses"]["joint_study"].split("; ")
    sequential = next((tag for tag in reversed(progress) if tag.startswith("BOOK_SEQUENTIAL_")), None)
    review = next((tag for tag in reversed(progress) if tag.startswith("C3_CUMULATIVE_")), None)
    stored_location = state["current_study_location"]
    location = load_pinned_location(stored_location, git, head)
    location_paths = {stored_location["archive_path"]} if isinstance(stored_location, dict) else set()
    assert location_paths <= tracked.keys(), "Missing pinned location archive"
    _, _, _, registry_bindings = load_pinned(git, head)
    assert all(tracked.get(path) == oid for path, oid in registry_bindings.items()), "Registry binding mismatch"
    binding_paths = sorted(required | {STATE, ISSUES} | set(session_paths) | location_paths | set(registry_bindings))
    bindings = {path: tracked[path] for path in binding_paths}
    plan = {
        "schema": "DALIUREN-CONTEXT-RECOVERY-R2",
        "authority": "DERIVED_ONLY",
        "current_instruction": instruction,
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
    raw = encode_receipt(plan)
    sys.stdout.buffer.write(raw)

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
