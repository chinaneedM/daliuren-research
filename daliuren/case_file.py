"""Editable local research-case records; recorded evidence is not computed output."""
import json
from pathlib import Path
from .case_replay import CaseRecord
from .chart_record import SelectedChartInput
from .chart_file import _snapshot, _decode_input, _unique_object, _reject_constant

FORMAT = "DLR_RESEARCH_CASE_R1"


def _validate(case):
    for value in (case.case_id, case.source_id, case.source_location):
        if not value.strip():
            raise ValueError("Case ID, source ID and location must be provided")
    for replay in case.replays:
        if not replay.key.strip() or not replay.note.strip():
            raise ValueError("Each replay requires an identity and rationale")
    for obs in case.observations:
        if not obs.source.strip():
            raise ValueError("Each observation requires a recorded source")
    return case


def loads_case(text):
    obj = json.loads(text, object_pairs_hook=_unique_object, parse_constant=_reject_constant)
    if type(obj) is not dict or set(obj) != {"format", "case"} or obj["format"] != FORMAT:
        raise ValueError("Invalid or unsupported research case file")
    return _validate(_decode_input(obj["case"], CaseRecord))


def _encode(case_fields):
    return json.dumps({"format": FORMAT, "case": case_fields},
                      ensure_ascii=False, indent=2, allow_nan=False) + "\n"


def dumps_case(case):
    if type(case) is not CaseRecord:
        raise ValueError("Expected a research case")
    data = _encode(_snapshot(case))
    loads_case(data)
    return data


def load_case(path):
    return loads_case(Path(path).read_text(encoding="utf-8"))


def save_case(path, case):
    data = dumps_case(case)
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(data)


def draft_case_text(inputs=None):
    """Incomplete draft by design: never copy computed fields into observations."""
    if inputs is None:
        inputs = SelectedChartInput("", "", "", "")
    if type(inputs) is not SelectedChartInput:
        raise ValueError("Draft requires one explicitly chosen chart input")
    return _encode({
        "case_id": "", "source_id": "", "source_location": "", "archive_path": "",
        "original_header": None, "observations": [],
        "replays": [{"key": "hypothesis_1", "inputs": _snapshot(inputs),
                     "note": "待核复算假设（非原始记录）", "is_header": False}],
        "feedback_note": None,
    })
