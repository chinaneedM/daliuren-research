"""Lossless, read-only navigation index for the legacy study-location field.

A leading session identifier is a locator, never an assertion of completion.
Unclassified lines, duplicate identifiers and original order are retained.
"""
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from scripts.context_archive_r3 import FIELD, ROOT, STATE, digest
from scripts.context_location_ref_r3 import load_location

ID = re.compile(r"^(?:SESSION|STUDY)-\d+(?=[\s:：._-]|$)")
PATH_ID = re.compile(r"(?:^|/)((?:SESSION|STUDY)-\d+)(?=[-_.]|$)")
MAX_OUTPUT = 3000


def build_index(value, work_paths):
    if not isinstance(value, str):
        raise TypeError("location must be string")
    paths = defaultdict(set)
    for path in work_paths:
        m = PATH_ID.search(path)
        if m:
            paths[m.group(1)].add(path)
    records = []
    for n, line in enumerate(value.split("\n"), 1):
        match = ID.match(line)
        identifier = match.group(0) if match else None
        candidates = sorted(paths.get(identifier, ()))
        records.append({"line": n, "id": identifier, "paths": candidates,
                        "sha256": digest(line), "text": line})
    return records


def reconstruct(records):
    if [r["line"] for r in records] != list(range(1, len(records) + 1)):
        raise ValueError("record order or range invalid")
    if any(digest(r["text"]) != r["sha256"] for r in records):
        raise ValueError("record digest mismatch")
    return "\n".join(r["text"] for r in records)


def summarize(value, records):
    if reconstruct(records) != value:
        raise ValueError("index does not cover original field")
    counts = Counter(r["id"] for r in records if r["id"])
    return {"source_sha256": digest(value), "bytes": len(value.encode("utf-8")),
            "lines": len(records), "numbered": sum(counts.values()),
            "distinct_ids": len(counts), "repeated_ids": sum(n > 1 for n in counts.values()),
            "unclassified": sum(r["id"] is None for r in records),
            "unresolved": sum(bool(r["id"]) and not r["paths"] for r in records),
            "ambiguous": sum(len(r["paths"]) > 1 for r in records),
            "coverage": "ALL_LINES_LOSSLESS", "semantics": "LOCATORS_ONLY"}


def page(records, *, identifier=None, unclassified=False, query=None, start=1, limit=5):
    if start < 1 or not 1 <= limit <= 20:
        raise ValueError("invalid pagination")
    matches = [r for r in records if
               (identifier is None or r["id"] == identifier)
               and (not unclassified or r["id"] is None)
               and (query is None or query in r["text"])]
    selected = []
    for r in matches[start - 1:start - 1 + limit]:
        # Do not truncate a record. Stop before the output budget is exceeded.
        candidate = selected + [r]
        envelope = {"matches": len(matches), "start": start, "records": candidate,
                    "next": start + len(candidate) if start + len(candidate) <= len(matches) else None}
        if len(json.dumps(envelope, ensure_ascii=False, separators=(",", ":"))) > MAX_OUTPUT:
            break
        selected = candidate
    if not selected and start <= len(matches):
        raise ValueError("single record exceeds output budget; use exact source line")
    return {"matches": len(matches), "start": start, "records": selected,
            "next": start + len(selected) if start + len(selected) <= len(matches) else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id")
    parser.add_argument("--unclassified", action="store_true")
    parser.add_argument("--contains")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    state = json.loads((ROOT / STATE).read_text(encoding="utf-8"))
    value = load_location(state[FIELD], lambda path: (ROOT / path).read_bytes())
    records = build_index(value, state["current_work_files"])
    report = summarize(value, records)
    if args.id or args.unclassified or args.contains is not None:
        report = page(records, identifier=args.id, unclassified=args.unclassified,
                      query=args.contains, start=args.start, limit=args.limit)
    print(json.dumps(report, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
