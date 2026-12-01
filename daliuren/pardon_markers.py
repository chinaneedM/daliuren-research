"""Source-bound seasonal 天赦 and two distinct monthly grace tables."""
from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarScenario
from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .seasonal_markers import Season, resolve_month_season
from .structure import BranchPosition, ChartStructure

RULESET = "R1_PARDON_MARKERS_AND_XUN_QUALIFICATION"
JINZHEN_GRACE = "戌丑辰未酉卯子午寅申巳亥"
CUNYAN_GRACE = "未酉亥丑卯巳" * 2
PARDON_BRANCHES = "寅午申子"
PARDON_STEMS = "戊甲戊甲"


class PardonKind(StrEnum):
    SEASONAL_PARDON = "天赦"
    JINZHEN_GRACE = "皇恩大赦（金针）"
    CUNYAN_GRACE = "皇恩（存验）"


@dataclass(frozen=True)
class PardonMarker:
    kind: PardonKind
    reference: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    source_id: str
    witness_ids: tuple[str, ...]


@dataclass(frozen=True)
class GraceTextVariant:
    month_branch: str
    recorded_branch: str
    witness_id: str = "DLR-WIT-0434"
    status: str = "UNRESOLVED_DIGITAL_TRANSCRIPTION_NOT_PROJECTED"


@dataclass(frozen=True)
class PardonChart:
    day_stem: str
    day_branch: str
    plate: Plate
    month_branch: str | None
    season: Season | None
    seasonal_pardon: PardonMarker | None
    required_pardon_stem: str | None
    matches_xun_stem: bool | None
    is_pardon_day: bool | None
    jinzhen_grace: PardonMarker | None
    cunyan_grace: PardonMarker | None
    recorded_variants: tuple[GraceTextVariant, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R012",)
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050", "DLR-OPEN-0094", "DLR-OPEN-0096", "DLR-OPEN-0097")
    qualification_witness_ids: tuple[str, ...] = ("DLR-WIT-0433", "DLR-WIT-0434")

    def pardon_slots(self, branches: tuple[str, ...], *, require_xun_stem: bool = False
                     ) -> tuple[bool | None, ...]:
        """Distinguish absence in a supplied scope from an unknown season.

        Qualification uses only the xun-dun stem on the seasonal branch.
        It is not the actual day-pillar predicate or a separate marker.
        """
        if any(branch not in BRANCHES for branch in branches):
            raise ValueError("Expected earthly branches")
        if self.seasonal_pardon is None:
            return tuple(None for _ in branches)
        target = self.seasonal_pardon.position.branch
        return tuple(branch == target and (not require_xun_stem or self.matches_xun_stem is True)
                     for branch in branches)

    def markers(self, *, grace_rule: PardonKind) -> tuple[PardonMarker, ...]:
        """Select one monthly grace table for a view; keep both in the record."""
        if grace_rule not in (PardonKind.JINZHEN_GRACE, PardonKind.CUNYAN_GRACE):
            raise ValueError("Expected a monthly grace table")
        grace = self.jinzhen_grace if grace_rule == PardonKind.JINZHEN_GRACE else self.cunyan_grace
        return tuple(item for item in (self.seasonal_pardon, grace) if item is not None)

    def for_heaven(self, branch: str, *, grace_rule: PardonKind) -> tuple[PardonMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(item for item in self.markers(grace_rule=grace_rule)
                     if item.position.branch == branch)

    def project(self, branches: tuple[str, ...], *, grace_rule: PardonKind
                ) -> tuple[tuple[PardonMarker, ...], ...]:
        return tuple(self.for_heaven(b, grace_rule=grace_rule) for b in branches)


def build_pardon_markers(chart: ChartStructure, *, month_branch: str | None = None,
                         season: Season | None = None) -> PardonChart:
    """Compute selected calendar inputs, not legal outcomes or auspiciousness."""
    m, season = resolve_month_season(month_branch, season)
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, reference, branch, source_id, witnesses):
        return PardonMarker(kind, reference, chart.project((branch,))[0],
                            dungan.for_heaven(branch), source_id, witnesses)

    pardon = required_stem = xun_match = day_match = None
    if season is not None:
        i = tuple(Season).index(season)
        branch, required_stem = PARDON_BRANCHES[i], PARDON_STEMS[i]
        pardon = marker(PardonKind.SEASONAL_PARDON, season.value, branch,
                        "DLR-SRC-0001", ("DLR-WIT-0434",))
        xun_match = pardon.palace_labels.xun_dun_stem == required_stem
        day_match = (chart.day_stem, chart.day_branch) == (required_stem, branch)

    grace = alternate = None
    variants = ()
    if m is not None:
        grace = marker(PardonKind.JINZHEN_GRACE, month_branch, JINZHEN_GRACE[m],
                       "DLR-SRC-0001", ("DLR-WIT-0435",))
        alternate = marker(PardonKind.CUNYAN_GRACE, month_branch, CUNYAN_GRACE[m],
                           "DLR-SRC-0001", ("DLR-WIT-0434",))
        if month_branch == "丑":
            variants = (GraceTextVariant(month_branch, "丑"),)

    return PardonChart(chart.day_stem, chart.day_branch, chart.plate, month_branch, season,
                       pardon, required_stem, xun_match, day_match, grace, alternate, variants)


def pardons_for_scenario(scenario: CalendarScenario) -> PardonChart:
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_pardon_markers(scenario.chart, month_branch=scenario.month_term.branch)
