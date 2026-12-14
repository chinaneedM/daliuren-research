"""R3 read-only prototype. No production state migration or semantic projection."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

if __package__:
    from .context_location_ref_r3 import load_location
else:
    from context_location_ref_r3 import load_location

ROOT = Path(__file__).resolve().parents[1]
STATE = "docs/PROJECT-CURRENT-STATE-R1.json"
FIELD = "current_study_location"
MAX_BYTES = 16384
TERMS = (STATE, "PROJECT-CURRENT-STATE-R1.json", FIELD,
         "highest_priority_next_action", "current_work_files", "pending_issue_ids")
SUFFIXES = {".py", ".mjs", ".js", ".ts", ".tsx", ".yml", ".yaml", ".ps1", ".sh", ".toml"}
SELF = {"scripts/context_archive_r3.py", "tests/test_context_archive_r3.py"}


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def pack(value, limit=MAX_BYTES):
    if not isinstance(value, str):
        raise TypeError("field must be a string")
    if type(limit) is not int or limit < 4 or limit > MAX_BYTES:
        raise ValueError("invalid chunk byte limit")
    chunks, buffer, size = [], [], 0
    for char in value:
        n = len(char.encode("utf-8"))
        if size + n > limit:
            chunks.append("".join(buffer))
            buffer, size = [], 0
        buffer.append(char)
        size += n
    if buffer:
        chunks.append("".join(buffer))
    manifest = {
        "schema": "R3-UTF8-CHUNKS-V1", "limit": limit,
        "sha256": digest(value), "bytes": len(value.encode("utf-8")),
        "codepoints": len(value),
        "chunks": [{"index": i, "bytes": len(c.encode("utf-8")), "sha256": digest(c)}
                   for i, c in enumerate(chunks)],
    }
    return manifest, chunks


def unpack(manifest, chunks):
    if not isinstance(manifest, dict) or manifest.get("schema") != "R3-UTF8-CHUNKS-V1":
        raise ValueError("unknown manifest")
    if not isinstance(chunks, list):
        raise ValueError("chunks must be ordered list")
    if any(not isinstance(c, str) for c in chunks):
        raise ValueError("invalid chunk type")
    value = "".join(chunks)
    try:
        expected, canonical = pack(value, manifest.get("limit"))
    except (TypeError, ValueError) as exc:
        raise ValueError("invalid archive") from exc
    if expected != manifest or canonical != chunks:
        raise ValueError("archive integrity or canonical chunk order mismatch")
    return value


def audit_consumers(root=ROOT):
    """Static literal scan of tracked executable/config text; not dynamic dependency proof."""
    result = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    paths = [p.decode("utf-8") for p in result.split(b"\0") if p]
    selected = [p for p in paths if Path(p).suffix in SUFFIXES and p not in SELF]
    matches, failures = {}, []
    for path in selected:
        try:
            content = (root / path).read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            failures.append(path)
            continue
        hits = [t for t in TERMS if t in content]
        if hits:
            matches[path] = hits
    return {"scanned": len(selected), "literal_matches": matches,
            "unreadable": failures, "scope": "TRACKED_EXECUTABLE_TEXT_LITERAL_ONLY"}


def audit(root=ROOT):
    state = json.loads((root / STATE).read_text(encoding="utf-8"))
    value = load_location(state[FIELD], lambda path: (root / path).read_bytes())
    manifest, chunks = pack(value)
    if unpack(manifest, chunks) != value:
        raise ValueError("round-trip mismatch")
    consumers = audit_consumers(root)
    return {"mode": "READ_ONLY_NO_MIGRATION", "state_version": state["state_version"],
            "field": FIELD, "bytes": manifest["bytes"], "codepoints": manifest["codepoints"],
            "sha256": manifest["sha256"], "chunks": len(chunks),
            "max_chunk_bytes": max((c["bytes"] for c in manifest["chunks"]), default=0),
            "roundtrip": True, "consumers": consumers}


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    report = audit()
    output = json.dumps(report, ensure_ascii=False, separators=(",", ":"))
    if len(output) > 3000:
        raise SystemExit("audit output exceeds budget; inspect consumers in bounded groups")
    print(output)
    if report["consumers"]["unreadable"]:
        raise SystemExit("consumer scan incomplete")
