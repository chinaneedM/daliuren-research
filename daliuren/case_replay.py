"""Source-bounded case comparison and path-level differences, not interpretation."""
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from .chart_record import ChartRecord, SelectedChartInput, build_chart_record
from .civil_record import CivilChartBatch
from .chart_file import _snapshot


class ComparisonStatus(StrEnum):
    MATCH = "MATCH"
    DIFFERENT = "DIFFERENT"
    UNAVAILABLE = "UNAVAILABLE"


@dataclass(frozen=True)
class Difference:
    path: str
    left_present: bool
    right_present: bool
    left: Any
    right: Any


def _child(path, key):
    return path + "/" + str(key).replace("~", "~0").replace("/", "~1")


def compare_records(left: ChartRecord | CivilChartBatch,
                    right: ChartRecord | CivilChartBatch) -> tuple[Difference, ...]:
    """Compare full stored snapshots. Array position is significant.

    Missing and explicit null are distinct. A path is a JSON Pointer;
    cross-schema comparisons are not valid comparisons of the same record type.
    """
    if type(left) is not type(right) or type(left) not in (ChartRecord, CivilChartBatch):
        raise ValueError("Compare records of the same supported kind")
    if left.schema != right.schema:
        raise ValueError("Compare records with the same schema")
    result = []

    def walk(a, b, path):
        if type(a) is dict and type(b) is dict:
            for key in sorted(a.keys() | b.keys()):
                if key not in a or key not in b:
                    result.append(Difference(_child(path, key), key in a, key in b,
                                             a.get(key), b.get(key)))
                else:
                    walk(a[key], b[key], _child(path, key))
        elif type(a) is list and type(b) is list:
            for i in range(max(len(a), len(b))):
                if i >= len(a) or i >= len(b):
                    result.append(Difference(_child(path, i), i < len(a), i < len(b),
                                             a[i] if i < len(a) else None,
                                             b[i] if i < len(b) else None))
                else:
                    walk(a[i], b[i], _child(path, i))
        elif type(a) is not type(b) or a != b:
            result.append(Difference(path, True, True, a, b))

    walk(_snapshot(left), _snapshot(right), "")
    return tuple(result)


@dataclass(frozen=True)
class Observation:
    path: str
    expected: str | bool | int | None
    source: str


@dataclass(frozen=True)
class ReplayInput:
    key: str
    inputs: SelectedChartInput
    note: str
    is_header: bool = False


@dataclass(frozen=True)
class CaseRecord:
    case_id: str
    source_id: str
    source_location: str
    archive_path: str
    original_header: SelectedChartInput | None
    observations: tuple[Observation, ...]
    replays: tuple[ReplayInput, ...]
    feedback_note: str | None = None

    def __post_init__(self):
        if not self.case_id or not self.observations or not self.replays:
            raise ValueError("A case requires identity, observations and replay inputs")
        if len({x.key for x in self.replays}) != len(self.replays):
            raise ValueError("Duplicate replay key")
        if len({x.path for x in self.observations}) != len(self.observations):
            raise ValueError("Duplicate observation path")
        headers = tuple(x for x in self.replays if x.is_header)
        if self.original_header is None:
            if headers:
                raise ValueError("Missing source header cannot have a header replay")
        elif len(headers) != 1 or headers[0].inputs != self.original_header:
            raise ValueError("Preserve exact original header replay")
        for obs in self.observations:
            if not obs.source or not obs.path.startswith("/"):
                raise ValueError("Observation needs source and an absolute path")
            if obs.expected is not None and type(obs.expected) not in (str, bool, int):
                raise ValueError("Only scalar source observations are supported")


@dataclass(frozen=True)
class ObservationResult:
    observation: Observation
    status: ComparisonStatus
    actual: Any


@dataclass(frozen=True)
class ReplayComparison:
    key: str
    transmission_key: str
    is_selected: bool
    results: tuple[ObservationResult, ...]

    @property
    def match_count(self) -> int:
        return sum(r.status == ComparisonStatus.MATCH for r in self.results)

    @property
    def different_count(self) -> int:
        return sum(r.status == ComparisonStatus.DIFFERENT for r in self.results)

    @property
    def unavailable_count(self) -> int:
        return sum(r.status == ComparisonStatus.UNAVAILABLE for r in self.results)

    @property
    def all_match(self) -> bool:
        return self.match_count == len(self.results)


@dataclass(frozen=True)
class ReplayReport:
    case: CaseRecord
    charts: tuple[tuple[str, ChartRecord], ...]
    comparisons: tuple[ReplayComparison, ...]


def _case_projection(chart, transmissions):
    """Fixed semantic paths, using one coherent transmission sequence at a time."""
    def fields(palace):
        d = palace.dungan
        return {"heaven": palace.heaven_branch, "earth": palace.earth_branch,
                "general": palace.general.display_name,
                "relative": d.branch_relative, "xun_dun": d.xun_dun_stem,
                "wuzi_dun": d.wuzi_yuandun_stem,
                "xun_void": d.is_xun_void, "landing_void": d.is_landing_void}

    lessons = {str(ref.lesson.number): {
        **fields(chart.on_earth(ref.palace_id)), "lower": ref.lesson.lower_display,
    } for ref in chart.lessons}
    result = {"day_stem": chart.inputs.day_stem, "day_branch": chart.inputs.day_branch,
              "month_general": chart.inputs.month_general, "hour": chart.inputs.chosen_hour,
              "offset": chart.plate.offset,
              "lessons": lessons,
              "palaces": {p.earth_branch: fields(p) for p in chart.palaces}}
    if transmissions is not None:
        result["transmissions"] = {
            str(ref.number): fields(chart.on_earth(ref.palace_id)) for ref in transmissions
        }
    return result


def _lookup(tree, path):
    node = tree
    for key in path.split("/")[1:]:
        key = key.replace("~1", "/").replace("~0", "~")
        if type(node) is not dict or key not in node:
            return False, None
        node = node[key]
    return True, node


def replay_case(case: CaseRecord) -> ReplayReport:
    """Compare only actually recorded fields; never choose a best-matching hypothesis."""
    charts, comparisons = [], []
    for replay in case.replays:
        chart = build_chart_record(replay.inputs)
        charts.append((replay.key, chart))
        choices = (("selected", True, chart.selected_transmissions),) if chart.selected_transmissions is not None else (
            tuple(("conditional:" + str(i), False, seq)
                  for i, seq in enumerate(chart.conditional_transmissions, 1))
            or (("unavailable", False, None),)
        )
        for key, selected, sequence in choices:
            tree = _case_projection(chart, sequence)
            rows = []
            for obs in case.observations:
                present, actual = _lookup(tree, obs.path)
                status = (ComparisonStatus.UNAVAILABLE if not present else
                          ComparisonStatus.MATCH if type(actual) is type(obs.expected)
                          and actual == obs.expected else ComparisonStatus.DIFFERENT)
                rows.append(ObservationResult(obs, status, actual))
            comparisons.append(ReplayComparison(replay.key, key, selected, tuple(rows)))
    return ReplayReport(case, tuple(charts), tuple(comparisons))
