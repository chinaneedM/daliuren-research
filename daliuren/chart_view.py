"""Presentation contract: project immutable chart records without recomputation."""
from dataclasses import dataclass

from .chart_record import ChartRecord, PalaceRecord, MarkerRecord, MarkerChoice
from .civil_record import CivilChartBatch

SCHEMA = "DLR_CHART_VIEW_R1"
# Rows top to bottom, columns left to right. The center is not a palace.
EARTH_GRID = (
    ("巳", "午", "未", "申"),
    ("辰", None, None, "酉"),
    ("卯", None, None, "戌"),
    ("寅", "丑", "子", "亥"),
)


@dataclass(frozen=True)
class RoleView:
    number: int
    lower: str | None
    palace: PalaceRecord

    @property
    def heaven_branch(self):
        return self.palace.heaven_branch

    @property
    def general_name(self):
        return self.palace.general.display_name

    @property
    def relative(self):
        return self.palace.dungan.branch_relative


@dataclass(frozen=True)
class TransmissionView:
    key: str
    is_selected: bool
    # Screen order top to bottom; logical roles are explicitly numbered.
    rows: tuple[RoleView, ...]


@dataclass(frozen=True)
class ChartView:
    record: ChartRecord
    grid: tuple[tuple[PalaceRecord | None, ...], ...]
    # Screen order left to right; first lesson is rightmost.
    lessons: tuple[RoleView, ...]
    transmissions: tuple[TransmissionView, ...]
    marker_choices: tuple[MarkerChoice, ...]
    unknown_markers: tuple[MarkerRecord, ...]
    schema: str = SCHEMA

    @property
    def selected_transmission(self):
        return next((row for row in self.transmissions if row.is_selected), None)


def build_chart_view(record: ChartRecord) -> ChartView:
    """No selection of unresolved alternatives, no changes to source fields."""
    if not isinstance(record, ChartRecord):
        raise TypeError("Expected a selected-input ChartRecord")
    grid = tuple(tuple(record.on_earth(branch) if branch is not None else None
                       for branch in row) for row in EARTH_GRID)
    lessons = tuple(RoleView(ref.lesson.number, ref.lesson.lower_display,
                             record.on_earth(ref.palace_id)) for ref in reversed(record.lessons))

    def transmission(key, selected, sequence):
        return TransmissionView(key, selected, tuple(
            RoleView(ref.number, None, record.on_earth(ref.palace_id))
            for ref in reversed(sequence)
        ))

    if record.selected_transmissions is not None:
        groups = (transmission("selected", True, record.selected_transmissions),)
    else:
        groups = tuple(transmission("conditional:" + str(i), False, sequence)
                       for i, sequence in enumerate(record.conditional_transmissions, 1))
    return ChartView(record, grid, lessons, groups, record.marker_choices,
                     tuple(m for m in record.markers if m.position is None))


@dataclass(frozen=True)
class CivilChartView:
    batch: CivilChartBatch
    scenarios: tuple[tuple[str, ChartView], ...]

    @property
    def selected(self):
        return self.scenarios[0][1] if self.batch.selected is not None else None


def build_civil_view(batch: CivilChartBatch) -> CivilChartView:
    """Keep the original civil scenario identity and all calendar evidence."""
    if not isinstance(batch, CivilChartBatch):
        raise TypeError("Expected a CivilChartBatch")
    return CivilChartView(batch, tuple((s.key, build_chart_view(s.chart)) for s in batch.scenarios))
