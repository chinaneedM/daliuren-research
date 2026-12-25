"""Display one verified handoff. The GitHub run conclusion must be checked separately."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from scripts.verify_project_state import ROOT
from scripts.context_review import indicators, load
from scripts.review_cycle import bounded, require
from scripts.recovery_receipt_transport import PAGE_SCHEMA, MAX_LINE_BYTES, MAX_PAGES, decode_line, decode_receipt

SCHEMAS = ("DALIUREN-CONTEXT-RECOVERY-R2", "DALIUREN-CONTEXT-RECOVERY-R3-COMPACT")
STAMP = re.compile(rb"^\d{4}-\d\d-\d\dT[\d:.]+Z[ \t]")


def decode(raw):
    return decode_line(raw)


def extract(lines, head):
    """Read only the two machine lines of one foundation-records job, never echo a log."""
    found = {}
    pages = []
    for raw in lines:
        machine_line = STAMP.sub(b"", raw.removeprefix(b"\xef\xbb\xbf"))
        line = machine_line.strip(b" \t\r\n")
        if not line.startswith(b'{"schema":"DALIUREN-CONTEXT-RECOVERY-'):
            continue
        require(len(machine_line) <= MAX_LINE_BYTES, "oversized receipt machine line")
        data = decode(line)
        schema = data["schema"]
        if schema == PAGE_SCHEMA:
            require(SCHEMAS[0] not in found and len(pages) < MAX_PAGES, "ambiguous R2 transport")
            pages.append(machine_line)
            continue
        require(schema in SCHEMAS and schema not in found, "ambiguous receipt")
        require(schema != SCHEMAS[0] or not pages, "mixed R2 transport")
        require(data["head"] == head, "stale receipt")
        found[schema] = data
    if pages:
        found[SCHEMAS[0]] = decode_receipt(b"".join(pages), head)
    require(len(found) == 2, "missing receipt")
    return [found[name] for name in SCHEMAS]


def compare(remote, local):
    # JSON true and 1 compare equal as Python values. Compare typed encodings instead.
    def canonical(data):
        return json.dumps(data, sort_keys=True, allow_nan=False, ensure_ascii=False)
    require(canonical(remote) == canonical(local), "remote receipt differs")


def audit(head, remote=None):
    def run(*cmd):
        return subprocess.check_output(cmd, cwd=ROOT, stderr=subprocess.PIPE)

    with TemporaryDirectory() as temp:
        paths = [Path(temp) / filename for filename in ("full.json", "compact.json")]
        for i, path in enumerate(paths):
            flags = ["--compact"] if i else []
            raw = run(sys.executable, "scripts/verify_project_state.py", "--resume-head", head, *flags)
            path.write_bytes(raw)
            if remote is not None:
                compare(remote[i], decode_receipt(raw, head))
        run("node", "scripts/verify_recovery_receipts_r3.mjs", head, *paths)
        data = decode(paths[1].read_bytes())
    blobs, rows = load(head)
    review = indicators(blobs, rows, data)
    return {"current_instruction": data["current_instruction"],
            "research_navigation_only": data["next_navigation"],
            **{key: data[key] for key in (
                "head", "tree", "state_version", "binding_count", "current_session_paths",
                "open_issue_count", "p0", "next_mode", "next_full_sha256",
                "joint_reading", "assistant_review")},
            "receipts": "LOCAL_AND_SUPPLIED_MATCH" if remote is not None else "LOCAL_REPLAY_ONLY",
            "ci": "CHECK_EXACT_REMOTE_RUNS", "history": "RETAINED_CHECK_RELEVANT_PAGES",
            "pre_0213": "HISTORICAL_ONLY_SEE_PILOT" if data["legacy_location_placeholder"] else None,
            "review": review}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--head", required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--receipts", nargs=2, metavar=("R2", "R3"), type=Path)
    group.add_argument("--job-log", help="foundation-records log file, or - for stdin")
    args = parser.parse_args()
    remote = None
    if args.job_log == "-":
        remote = extract(sys.stdin.buffer, args.head)
    elif args.job_log:
        with open(args.job_log, "rb") as stream:
            remote = extract(stream, args.head)
    elif args.receipts:
        remote = [decode_receipt(p.read_bytes(), args.head) for p in args.receipts]
    result = audit(args.head, remote)
    print(bounded(result))
    if not result["research_navigation_only"]:
        sys.exit("READ_PINNED_NEXT_PAGES")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, RecursionError, subprocess.CalledProcessError) as exc:
        sys.exit("RECOVERY_UNVERIFIED " + type(exc).__name__ + " | inspect pinned inputs separately")
