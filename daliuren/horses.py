"""Year/month/day branch horses and separately calculated 天马."""

from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarScenario
from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .structure import BranchPosition, ChartStructure, THREE_HARMONIES
from .transmissions import HORSE, shift

RULESET = "R1_BRANCH_HORSES_AND_MONTH_TIANMA"
WITNESS_IDS = ("DLR-WIT-0524", "DLR-WIT-0525")


class HorseKind(StrEnum):
    YEAR = "年支驿马"
    MONTH = "月支驿马"
    DAY = "日支驿马"
    TIANMA = "天马"


class HorseSource(StrEnum):
    YEAR_BRANCH = "CURRENT_YEAR_BRANCH"
    MONTH_BRANCH = "MONTH_BRANCH"
    DAY_BRANCH = "DAY_BRANCH"


class HorseRule(StrEnum):
    THREE_HARMONY = "THREE_HARMONY_HORSE"
    TIANMA_WU_DOUBLE_STEP = "TIANMA_WU_DOUBLE_STEP"


@dataclass(frozen=True)
class HorseMarker:
    kind: HorseKind
    source: HorseSource
    reference_branch: str
    rule: HorseRule
    harmony_members: tuple[str, str, str] | None
    position: BranchPosition
    palace_labels: DunganPalaceLabel


@dataclass(frozen=True)
class HorseGroup:
    """Common heaven occurrence, not a count of independent evidence."""
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    markers: tuple[HorseMarker, ...]


@dataclass(frozen=True)
class HorseChart:
    day_branch: str
    plate: Plate
    current_year_branch: str | None
    month_branch: str | None
    year_horse: HorseMarker | None
    month_horse: HorseMarker | None
    day_horse: HorseMarker
    tianma: HorseMarker | None
    ruleset: str = RULESET
    witness_ids: tuple[str, ...] = WITNESS_IDS
    rule_ids: tuple[str, ...] = ("DLR-C2-R012", "DLR-C2-R014")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050", "DLR-OPEN-0086", "DLR-OPEN-0089")

    @property
    def markers(self) -> tuple[HorseMarker, ...]:
        return tuple(item for item in (self.year_horse, self.month_horse,
                                       self.day_horse, self.tianma) if item is not None)

    def for_heaven(self, branch: str) -> tuple[HorseMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(item for item in self.markers if item.position.branch == branch)

    def project(self, branches: tuple[str, ...]) -> tuple[tuple[HorseMarker, ...], ...]:
        return tuple(self.for_heaven(branch) for branch in branches)

    @property
    def groups(self) -> tuple[HorseGroup, ...]:
        rows = []
        for branch in BRANCHES:
            markers = self.for_heaven(branch)
            if markers:
                rows.append(HorseGroup(markers[0].position, markers[0].palace_labels, markers))
        return tuple(rows)


def build_horses(chart: ChartStructure, *, current_year_branch: str | None = None,
                 month_branch: str | None = None) -> HorseChart:
    """Use selected year/month inputs, preserving unknowns and source roles.

    The branch horses share one lookup, but the roles of the inputs differ.
    The month horse and 天马 share the month input, not their rule.
    """
    for value in (current_year_branch, month_branch):
        if value is not None and value not in BRANCHES:
            raise ValueError("Expected a selected earthly branch or None")
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, source, reference, rule):
        if reference is None:
            return None
        if rule is HorseRule.THREE_HARMONY:
            branch = HORSE[reference]
            harmony = next(group.members for group in THREE_HARMONIES if reference in group.members)
        else:
            month_index = (BRANCHES.index(reference) - BRANCHES.index("寅")) % 12
            branch = shift("午", 2 * month_index)
            harmony = None
        return HorseMarker(kind, source, reference, rule, harmony,
                           chart.project((branch,))[0], dungan.for_heaven(branch))

    return HorseChart(
        chart.day_branch, chart.plate, current_year_branch, month_branch,
        marker(HorseKind.YEAR, HorseSource.YEAR_BRANCH, current_year_branch, HorseRule.THREE_HARMONY),
        marker(HorseKind.MONTH, HorseSource.MONTH_BRANCH, month_branch, HorseRule.THREE_HARMONY),
        marker(HorseKind.DAY, HorseSource.DAY_BRANCH, chart.day_branch, HorseRule.THREE_HARMONY),
        marker(HorseKind.TIANMA, HorseSource.MONTH_BRANCH, month_branch, HorseRule.TIANMA_WU_DOUBLE_STEP),
    )


def horses_for_scenario(scenario: CalendarScenario) -> HorseChart:
    """Keep solar-month alternatives on their own selected plate."""
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_horses(scenario.chart, current_year_branch=scenario.markers.current_year_branch,
                        month_branch=scenario.month_term.branch)
