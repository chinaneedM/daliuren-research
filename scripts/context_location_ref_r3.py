"""Candidate R3 state-field reference contract. No production migration.

A content-addressed immutable archive plus a literal append suffix reconstructs
the legacy string exactly. This is storage compatibility, not semantic triage.
"""
import hashlib
import re

SCHEMA = "R3-LOCATION-REFERENCE-V1"
PREFIX = "docs/context-archive/location/"
KEYS = {"schema", "archive_path", "archive_sha256", "archive_utf8_bytes",
        "archive_codepoints", "append_suffix"}


def archive_path(sha):
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise ValueError("invalid archive digest")
    return PREFIX + sha + ".txt"


def make_reference(value):
    if not isinstance(value, str):
        raise TypeError("legacy location must be string")
    raw = value.encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    return {"schema": SCHEMA, "archive_path": archive_path(sha),
            "archive_sha256": sha, "archive_utf8_bytes": len(raw),
            "archive_codepoints": len(value), "append_suffix": ""}, raw


def validate_reference(value):
    if not isinstance(value, dict) or set(value) != KEYS or value["schema"] != SCHEMA:
        raise ValueError("invalid reference schema")
    if value["archive_path"] != archive_path(value["archive_sha256"]):
        raise ValueError("archive path not content-addressed")
    for key in ("archive_utf8_bytes", "archive_codepoints"):
        if type(value[key]) is not int or value[key] < 0:
            raise ValueError("invalid archive length")
    if not isinstance(value["append_suffix"], str):
        raise ValueError("invalid append suffix")
    value["append_suffix"].encode("utf-8")


def load_location(value, read_archive):
    """read_archive(path) must return exact bytes from the same pinned tree."""
    if isinstance(value, str):
        return value
    validate_reference(value)
    raw = read_archive(value["archive_path"])
    if not isinstance(raw, bytes):
        raise TypeError("archive reader must return bytes")
    if len(raw) != value["archive_utf8_bytes"]:
        raise ValueError("archive byte length mismatch")
    if hashlib.sha256(raw).hexdigest() != value["archive_sha256"]:
        raise ValueError("archive digest mismatch")
    original = raw.decode("utf-8")
    if len(original) != value["archive_codepoints"]:
        raise ValueError("archive codepoint length mismatch")
    return original + value["append_suffix"]


def append_location(value, suffix, read_archive):
    """Literal append only; caller supplies separators. Does not write files."""
    if not isinstance(suffix, str):
        raise TypeError("suffix must be string")
    suffix.encode("utf-8")
    original = load_location(value, read_archive)
    if isinstance(value, str):
        return original + suffix
    updated = dict(value)
    updated["append_suffix"] += suffix
    return updated


def compact_location(value, read_archive):
    """Return new reference and exact immutable bytes, without deleting history."""
    return make_reference(load_location(value, read_archive))


def load_pinned_location(value, git, head):
    """Archive is read from the exact commit, not the checkout or branch."""
    if not isinstance(head, str) or not re.fullmatch(r"[0-9a-f]{40}", head):
        raise ValueError("full commit SHA required")
    if git("rev-parse", f"{head}^{{commit}}").decode().strip() != head:
        raise ValueError("expected exact commit")
    return load_location(value, lambda path: git("cat-file", "blob", f"{head}:{path}"))


def verify_append_transition(old, new, read_old, read_new):
    """Guard for normal append-only work or lossless storage compaction."""
    previous = load_location(old, read_old)
    current = load_location(new, read_new)
    if not current.startswith(previous):
        raise ValueError("location history changed or removed")
    return len(current) - len(previous)
