"""Read-only, exact-commit NEXT inventory and bounded source navigation.

A display boundary is not a determination that historical obligations are closed.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from scripts.context_transition_r3 import read_state
from scripts.verify_project_state import project_next_action

ROOT = Path(__file__).resolve().parents[1]
FIELD = "highest_priority_next_action"
MAX_OUTPUT = 3000
MAX_SEGMENT = 600


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def encoded(report):
    return json.dumps(report, ensure_ascii=False, separators=(",", ":"))


def bounded(report):
    if len(encoded(report)) > MAX_OUTPUT:
        raise ValueError("output budget exceeded")
    return report


def inventory(value, work_unit=None):
    if not isinstance(value, str):
        raise TypeError("NEXT must be text")
    active, meta = project_next_action(value, work_unit)
    mode = meta["mode"] if meta else "FULL"
    lines = value.split("\n")
    return bounded({"schema": "R3-NEXT-INVENTORY-V1", "sha256": digest(value),
                    "codepoints": len(value), "utf8_bytes": len(value.encode("utf-8")),
                    "lines": len(lines), "mode": mode,
                    "active_navigation": active if mode in ("FULL", "ACTIVE_PREFIX_ONLY") else None,
                    "historical_tail_sha256": meta.get("historical_tail_sha256") if meta else None,
                    "unresolved_semantics": "NOT_CLASSIFIED_OR_CLOSED"})


def locate(value, query=None):
    """Literal case-sensitive match; preserves original line numbering."""
    return [(i, line) for i, line in enumerate(value.split("\n"), 1)
            if query is None or query in line]


def page(value, *, query=None, start=1, limit=5):
    if type(start) is not int or start < 1 or type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("invalid page")
    if query is not None and (not isinstance(query, str) or not query):
        raise ValueError("query must be nonempty text")
    matches = locate(value, query)
    selected = []
    for line_no, line in matches[start-1:start-1+limit]:
        candidate = selected + [{"line": line_no, "codepoints": len(line),
                                 "sha256": digest(line)}]
        report = {"schema": "R3-NEXT-LOCATORS-V1", "source_sha256": digest(value),
                  "matches": len(matches), "start": start, "records": candidate,
                  "next": start + len(candidate) if start + len(candidate) <= len(matches) else None}
        if len(encoded(report)) + 51 > MAX_OUTPUT:
            break
        selected = candidate
    if not selected and start <= len(matches):
        raise ValueError("page cannot fit output budget")
    return bounded({"schema": "R3-NEXT-LOCATORS-V1", "source_sha256": digest(value),
                    "matches": len(matches), "start": start, "records": selected,
                    "next": start + len(selected) if start + len(selected) <= len(matches) else None})


def segment(value, line, offset=0, count=MAX_SEGMENT):
    lines = value.split("\n")
    if type(line) is not int or not 1 <= line <= len(lines):
        raise ValueError("invalid source line")
    text = lines[line-1]
    if type(offset) is not int or not 0 <= offset <= len(text):
        raise ValueError("invalid offset")
    if type(count) is not int or not 1 <= count <= MAX_SEGMENT:
        raise ValueError("invalid segment size")
    end = min(len(text), offset+count)
    # JSON escaping can expand control characters; keep exact segments and
    # shrink the window, never silently discard the remainder.
    while True:
        report = {"schema": "R3-NEXT-SEGMENT-V1", "source_sha256": digest(value),
                  "line": line, "line_sha256": digest(text), "line_codepoints": len(text),
                  "offset": offset, "end": end, "text": text[offset:end],
                  "next_offset": end if end < len(text) else None}
        if len(encoded(report)) + 51 <= MAX_OUTPUT:
            return report
        if end <= offset:
            raise ValueError("segment cannot fit")
        end = offset + (end-offset)//2
        if end == offset and offset < len(text):
            raise ValueError("single codepoint cannot fit")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--head", required=True)
    parser.add_argument("--contains")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--line", type=int)
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    def git(*argv):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(ROOT), *argv])
    state = read_state(git, args.head)
    value = state[FIELD]
    if args.line is not None:
        result = segment(value, args.line, args.offset)
    elif args.list or args.contains is not None:
        result = page(value, query=args.contains, start=args.start, limit=args.limit)
    else:
        result = inventory(value, state["last_completed_work_unit"])
    print(encoded(bounded(dict(result, head=args.head))))


if __name__ == "__main__":
    main()
