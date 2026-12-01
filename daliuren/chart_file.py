"""Versioned JSON snapshots with strict replay, not trusted deserialization."""
from dataclasses import fields, is_dataclass
from datetime import date, datetime, timedelta
from enum import Enum
from hashlib import sha256
import json
from pathlib import Path
from types import UnionType
from typing import get_args, get_origin, get_type_hints

from .chart_record import ChartRecord, SelectedChartInput, build_chart_record
from .civil_record import CivilChartBatch, CivilChartInput, build_civil_charts
from .solar_months import SolarTermTable

FORMAT = "DLR_CHART_FILE_R1"


class ChartFileError(ValueError):
    """Invalid, unsupported, or non-reproducible file."""


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def _snapshot(value):
    """Encode every stored dataclass field, in stable JSON primitives.

    Properties are reconstructed from their defining fields. Sets are
    canonically sorted; arrays retain order and repetitions.
    """
    if isinstance(value, Enum):
        return _snapshot(value.value)
    if value is None or type(value) in (str, int, bool):
        return value
    if isinstance(value, datetime):
        return {"iso": value.isoformat(), "fold": value.fold}
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, timedelta):
        return (value.days * 86400 + value.seconds) * 1000000 + value.microseconds
    if is_dataclass(value) and not isinstance(value, type):
        return {field.name: _snapshot(getattr(value, field.name)) for field in fields(value)}
    if isinstance(value, (tuple, list)):
        return [_snapshot(item) for item in value]
    if isinstance(value, (set, frozenset)):
        return sorted((_snapshot(item) for item in value), key=_canonical)
    if isinstance(value, dict) and all(type(k) is str for k in value):
        return {k: _snapshot(v) for k, v in value.items()}
    raise ChartFileError("Unsupported snapshot value: " + type(value).__name__)


def _decode_input(value, annotation):
    """Only called for explicitly whitelisted input dataclasses, never a class in the file."""
    if get_origin(annotation) is UnionType:
        for option in get_args(annotation):
            try:
                return _decode_input(value, option)
            except (ValueError, TypeError):
                continue
        raise ChartFileError("Invalid input union value")
    if annotation in (str, int, bool, type(None)):
        if type(value) is not annotation:
            raise ChartFileError("Input primitive type mismatch")
        return value
    if annotation is datetime:
        if (type(value) is not dict or set(value) != {"iso", "fold"}
                or type(value["iso"]) is not str or type(value["fold"]) is not int
                or value["fold"] not in (0, 1)):
            raise ChartFileError("Invalid datetime")
        return datetime.fromisoformat(value["iso"]).replace(fold=value["fold"])
    if annotation is timedelta:
        if type(value) is not int:
            raise ChartFileError("Invalid duration")
        return timedelta(microseconds=value)
    if isinstance(annotation, type) and issubclass(annotation, Enum):
        if type(value) is not str:
            raise ChartFileError("Invalid enum value")
        return annotation(value)
    if get_origin(annotation) is tuple:
        args = get_args(annotation)
        if type(value) is not list or len(args) != 2 or args[1] is not Ellipsis:
            raise ChartFileError("Invalid tuple input")
        return tuple(_decode_input(item, args[0]) for item in value)
    if is_dataclass(annotation):
        hints = get_type_hints(annotation)
        names = {field.name for field in fields(annotation)}
        if type(value) is not dict or set(value) != names:
            raise ChartFileError("Input fields differ from schema")
        return annotation(**{k: _decode_input(value[k], hints[k]) for k in names})
    raise ChartFileError("Unsupported input annotation")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ChartFileError("Duplicate JSON key: " + key)
        result[key] = value
    return result


def _reject_constant(value):
    raise ChartFileError("Non-finite JSON number: " + value)


def dumps_chart(record: ChartRecord | CivilChartBatch) -> str:
    """Create a deterministic, human-readable UTF-8 JSON document."""
    if type(record) is ChartRecord:
        kind = "selected"
    elif type(record) is CivilChartBatch:
        kind = "civil"
    else:
        raise ChartFileError("Expected a chart record or civil batch")
    payload = {"format": FORMAT, "kind": kind, "record": _snapshot(record)}
    envelope = {**payload, "sha256": sha256(_canonical(payload)).hexdigest()}
    return json.dumps(envelope, ensure_ascii=False, sort_keys=True, indent=2,
                      allow_nan=False) + "\n"


def loads_chart(data: str) -> ChartRecord | CivilChartBatch:
    """Validate format, digest and complete replay using current supported rules.

    A matching digest detects accidental changes, not authorship. Replay
    rejects internally inconsistent data even with a recomputed digest.
    Historical rules or timezone data that no longer reproduce must be
    investigated, not silently upgraded. Only input fields are decoded.
    """
    if type(data) is not str:
        raise ChartFileError("Expected JSON text")
    try:
        envelope = json.loads(data, object_pairs_hook=_unique_object,
                              parse_constant=_reject_constant)
        if type(envelope) is not dict or set(envelope) != {"format", "kind", "record", "sha256"}:
            raise ChartFileError("Invalid chart file envelope")
        if envelope["format"] != FORMAT:
            raise ChartFileError("Unsupported chart file version")
        payload = {k: envelope[k] for k in ("format", "kind", "record")}
        if envelope["sha256"] != sha256(_canonical(payload)).hexdigest():
            raise ChartFileError("Chart file digest mismatch")
        raw = envelope["record"]
        if type(raw) is not dict:
            raise ChartFileError("Invalid chart snapshot")
        if envelope["kind"] == "selected":
            inp = _decode_input(raw["inputs"], SelectedChartInput)
            rebuilt = build_chart_record(inp)
        elif envelope["kind"] == "civil":
            inp = _decode_input(raw["inputs"], CivilChartInput)
            table = _decode_input(raw["table"], SolarTermTable)
            rebuilt = build_civil_charts(inp, table=table)
        else:
            raise ChartFileError("Unsupported record kind")
        if _canonical(raw) != _canonical(_snapshot(rebuilt)):
            raise ChartFileError("Chart replay mismatch: stored fields or rules differ")
        return rebuilt
    except ChartFileError:
        raise
    except (ValueError, TypeError, KeyError, OverflowError, RecursionError) as exc:
        raise ChartFileError("Invalid chart file: " + str(exc)) from exc


def save_chart(path: str | Path, record: ChartRecord | CivilChartBatch) -> None:
    """Write UTF-8 JSON to a new file; existing records are never overwritten."""
    data = dumps_chart(record)
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(data)


def load_chart(path: str | Path) -> ChartRecord | CivilChartBatch:
    """Read and replay a UTF-8 chart file; filesystem errors propagate."""
    return loads_chart(Path(path).read_text(encoding="utf-8"))
