"""Read the typed location preceding SESSION-0213 without rewriting the inherited log."""
import argparse
import hashlib
import json
import subprocess
import sys

from scripts.context_location_ref_r3 import load_pinned_location
from scripts.context_review import git
from scripts.context_transition_r3 import FIELD, STATE, read_state
from scripts.review_cycle import bounded, require, unique_keys

BEFORE = "9d6aa419db623009a064a57112395e4175b75b14"
AFTER = "653aa82dc7e9642a9054a86a9e537bbf874bedb5"
OLD_BLOB = "2743a3fe62cc4b4b432dd7ab3c42cd88e3efa2d8"
NEW_BLOB = "17d8b87e6e6df2421155e9631b1dcd499cfeec6f"
OBJECT_SHA256 = "bd73dadf4679584c53c02c85760d50f059b1ab0fe16f03bfc1ec4e5ca6c3d430"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True, allow_nan=False)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def historical_location(head, run=git):
    state = read_state(run, head)
    live = load_pinned_location(state[FIELD], run, head)
    require(run("rev-parse", AFTER + "^").decode().strip() == BEFORE, "wrong parent")

    def historical(commit, expected):
        oid = run("rev-parse", commit + ":" + STATE).decode().strip()
        require(oid == expected, "wrong historical state blob")
        return json.loads(run("cat-file", "blob", oid).decode("utf-8"), object_pairs_hook=unique_keys)[FIELD]

    value = historical(BEFORE, OLD_BLOB)
    prefix = historical(AFTER, NEW_BLOB)
    require(isinstance(value, dict) and len(value) == 11 and digest(canonical(value)) == OBJECT_SHA256,
            "historical location digest mismatch")
    require(isinstance(prefix, str) and prefix.startswith("[object Object]\nSESSION-0213 ") and
            live.startswith(prefix), "unverified history boundary")
    return value


def page(head, key, value, offset):
    """Concatenate fragments, verify the field digest, then JSON-decode once."""
    encoded = canonical(value)
    require(type(offset) is int and 0 <= offset < len(encoded), "invalid offset")
    stop = min(offset + 1400, len(encoded))
    base = {"head": head, "source": BEFORE, "scope": "HISTORICAL_ONLY",
            "field": key, "field_sha256": digest(encoded), "codepoints": len(encoded), "offset": offset}
    while stop > offset:
        row = dict(base, fragment=encoded[offset:stop],
                   next_offset=stop if stop < len(encoded) else None)
        if len(canonical(row)) + 1 <= 3000:
            return row
        stop = offset + (stop - offset) // 2
    raise ValueError("cannot fit one codepoint")


def inventory(head, obj):
    restored = {}
    pages = maximum = 0
    for key, value in obj.items():
        parts, offset = [], 0
        while offset is not None:
            row = page(head, key, value, offset)
            raw = bounded(row)
            maximum = max(maximum, len(raw) + 1)
            row = json.loads(raw)
            parts.append(row["fragment"])
            offset = row["next_offset"]
            pages += 1
        joined = "".join(parts)
        require(digest(joined) == row["field_sha256"], "field mismatch")
        restored[key] = json.loads(joined)
    require(canonical(restored) == canonical(obj), "lossy reconstruction")
    return {"schema": "DLR-PRE0213-V1", "scope": "HISTORICAL_ONLY", "head": head,
            "source": BEFORE, "transition": AFTER, "fields": sorted(obj), "pages": pages,
            "max_page_chars": maximum, "canonical_bytes": len(canonical(obj).encode()),
            "object_sha256": digest(canonical(restored)), "result": "PASS"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--head", required=True)
    parser.add_argument("--field")
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    obj = historical_location(args.head)
    if args.field is None:
        require(args.offset == 0, "offset without field")
        result = inventory(args.head, obj)
    else:
        result = page(args.head, args.field, obj[args.field], args.offset)
    print(bounded(result))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit("HISTORY_UNVERIFIED " + type(exc).__name__ +
                 " | verify the two historical commits and current prefix")
