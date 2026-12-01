"""Year-branch markers and the source-bound 丧门/吊客 direction conflict."""
from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarMarker, CalendarScenario, build_calendar_markers
from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .structure import BranchPosition, ChartStructure
from .transmissions import shift

RULESET = "R1_DAQUAN_ANNUAL_MARKERS"
WITNESSES = ("DLR-WIT-0457", "DLR-WIT-0566")


class AnnualKind(StrEnum):
    MOURNING_GATE = "丧门"
    CONDOLENCE = "吊客"
    OLD_YEAR = "病符"


@dataclass(frozen=True)
class AnnualMarker:
    kind: AnnualKind
    reference_year_branch: str
    offset: int
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    witness_ids: tuple[str, ...] = WITNESSES


@dataclass(frozen=True)
class DirectionCandidate:
    """A sensitivity comparison, not a separately established historical school."""
    mourning_gate: AnnualMarker
    condolence: AnnualMarker
    status: str = "UNRESOLVED_REVERSED_DIRECTION_HYPOTHESIS"
    source_id: str = "DLR-SRC-0001"
    source_pages: tuple[int, ...] = (126, 246)


@dataclass(frozen=True)
class AnnualChart:
    plate: Plate
    current_year_branch: str | None
    year: CalendarMarker | None
    year_break: CalendarMarker | None
    mourning_gate: AnnualMarker | None
    condolence: AnnualMarker | None
    old_year: AnnualMarker | None
    direction_candidate: DirectionCandidate | None
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R012", "DLR-C2-R013")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050", "DLR-OPEN-0061", "DLR-OPEN-0097")

    @property
    def markers(self) -> tuple[CalendarMarker | AnnualMarker, ...]:
        """Canonical positions only; 大耗 is an alias on 岁破."""
        return tuple(x for x in (self.year, self.year_break, self.mourning_gate,
                                 self.condolence, self.old_year) if x is not None)

    def for_heaven(self, branch: str) -> tuple[CalendarMarker | AnnualMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(x for x in self.markers if x.position.branch == branch)

    def project(self, branches: tuple[str, ...]
                ) -> tuple[tuple[CalendarMarker | AnnualMarker, ...], ...]:
        return tuple(self.for_heaven(branch) for branch in branches)


def build_annual_markers(chart: ChartStructure, *, current_year_branch: str | None = None
                         ) -> AnnualChart:
    """Use only the supplied current year, never natal year or inferred year boundary."""
    calendar = build_calendar_markers(chart, current_year_branch=current_year_branch)
    if current_year_branch is None:
        return AnnualChart(chart.plate, None, None, None, None, None, None, None)
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, offset, witnesses=WITNESSES):
        branch = shift(current_year_branch, offset)
        return AnnualMarker(kind, current_year_branch, offset, chart.project((branch,))[0],
                            dungan.for_heaven(branch), witnesses)

    gate = marker(AnnualKind.MOURNING_GATE, 2)
    guest = marker(AnnualKind.CONDOLENCE, -2)
    old_year = marker(AnnualKind.OLD_YEAR, -1)
    reversed_pair = DirectionCandidate(
        marker(AnnualKind.MOURNING_GATE, -2, ()),
        marker(AnnualKind.CONDOLENCE, 2, ()),
    )
    return AnnualChart(chart.plate, current_year_branch, calendar.year, calendar.year_break,
                       gate, guest, old_year, reversed_pair)


def annual_for_scenario(scenario: CalendarScenario) -> AnnualChart:
    """Use the scenario's explicit year; different month generals relocate all positions."""
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_annual_markers(scenario.chart,
                                current_year_branch=scenario.markers.current_year_branch)
