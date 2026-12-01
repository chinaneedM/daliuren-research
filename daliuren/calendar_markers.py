"""Explicit calendar-derived chart markers; no inferred year boundary."""

from dataclasses import dataclass
from enum import StrEnum

from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate, make_plate
from .solar_months import SolarMonths, TermBranch
from .structure import BranchPosition, ChartStructure, build_chart_structure
from .transmissions import shift

RULESET = "R1_CALENDAR_MARKERS_WITH_MONTH_BREAK_CANDIDATES"
SIX_BREAK = dict(zip(BRANCHES, "酉辰亥午丑申卯戌巳子未寅"))


class CalendarKind(StrEnum):
    YEAR = "太岁"
    YEAR_BREAK = "岁破"
    MONTH = "月建"
    MONTH_BREAK_OPPOSITION = "月破（冲月建口径）"
    MONTH_BREAK_JINZHEN_P246 = "绞神（月破称法候选）"
    MONTH_GENERAL = "月将"


class CalendarSource(StrEnum):
    YEAR_BRANCH = "CURRENT_YEAR_BRANCH"
    MONTH_BRANCH = "MONTH_BRANCH"
    MONTH_GENERAL = "SELECTED_MONTH_GENERAL"


@dataclass(frozen=True)
class CalendarMarker:
    kind: CalendarKind
    source: CalendarSource
    reference_symbol: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    aliases: tuple[str, ...] = ()


@dataclass(frozen=True)
class CalendarMarkers:
    plate: Plate
    current_year_branch: str | None
    month_branch: str | None
    year: CalendarMarker | None
    year_break: CalendarMarker | None
    month: CalendarMarker | None
    month_break_opposition: CalendarMarker | None
    month_break_jinzhen_p246: CalendarMarker | None
    month_general: CalendarMarker
    ruleset: str = RULESET
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050", "DLR-OPEN-0056", "DLR-OPEN-0097")
    rule_ids: tuple[str, ...] = ("DLR-C2-R012", "DLR-C2-R013")

    @property
    def markers(self) -> tuple[CalendarMarker, ...]:
        return tuple(item for item in (
            self.year, self.year_break, self.month, self.month_break_opposition,
            self.month_break_jinzhen_p246, self.month_general
        ) if item is not None)

    def for_heaven(self, branch: str) -> tuple[CalendarMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(item for item in self.markers if item.position.branch == branch)

    def project(self, branches: tuple[str, ...]) -> tuple[tuple[CalendarMarker, ...], ...]:
        return tuple(self.for_heaven(branch) for branch in branches)


@dataclass(frozen=True)
class CalendarScenario:
    month_term: TermBranch
    general_term: TermBranch
    solar_months: SolarMonths
    chart: ChartStructure
    markers: CalendarMarkers


def build_calendar_markers(chart: ChartStructure, *, current_year_branch: str | None = None,
                           month_branch: str | None = None) -> CalendarMarkers:
    """Locate known inputs on a selected plate. Missing year/month stay unknown.

    Opposition and p246 six-break interpretations are competing month-break
    labels, not two independent witnesses or a resolved historical rule.
    """
    for value in (current_year_branch, month_branch):
        if value is not None and value not in BRANCHES:
            raise ValueError("Expected an earthly branch or None")
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, source, reference, branch, aliases=()):
        return CalendarMarker(kind, source, reference, chart.project((branch,))[0],
                              dungan.for_heaven(branch), aliases)

    y, m, g = current_year_branch, month_branch, chart.plate.month_general
    return CalendarMarkers(
        plate=chart.plate, current_year_branch=y, month_branch=m,
        year=None if y is None else marker(CalendarKind.YEAR, CalendarSource.YEAR_BRANCH, y, y),
        year_break=None if y is None else marker(CalendarKind.YEAR_BREAK, CalendarSource.YEAR_BRANCH,
                                                y, shift(y, 6), ("大耗",)),
        month=None if m is None else marker(CalendarKind.MONTH, CalendarSource.MONTH_BRANCH, m, m),
        month_break_opposition=None if m is None else marker(
            CalendarKind.MONTH_BREAK_OPPOSITION, CalendarSource.MONTH_BRANCH, m, shift(m, 6)),
        month_break_jinzhen_p246=None if m is None else marker(
            CalendarKind.MONTH_BREAK_JINZHEN_P246, CalendarSource.MONTH_BRANCH, m, SIX_BREAK[m]),
        month_general=marker(CalendarKind.MONTH_GENERAL, CalendarSource.MONTH_GENERAL, g, g, ("太阳",)),
    )


def calendar_marker_scenarios(day_stem: str, day_branch: str, chosen_hour: str,
                              solar_months: SolarMonths, *,
                              current_year_branch: str | None = None,
                              supplied_month_branch: str | None = None,
                              supplied_month_general: str | None = None
                              ) -> tuple[CalendarScenario, ...]:
    """Project each retained solar candidate pair on its own reconstructed plate.

    A supplied compatible value selects that scenario; an incompatible value
    raises instead of silently overriding a source-bound calendar. Manual
    historical charts use build_calendar_markers without a solar table.
    """
    def select(choice, supplied):
        candidates = tuple(item for item in choice.candidates
                           if supplied is None or item.branch == supplied)
        if not candidates:
            raise ValueError("Supplied branch conflicts with solar-term candidates")
        return candidates

    months = select(solar_months.month_branch, supplied_month_branch)
    generals = select(solar_months.month_general, supplied_month_general)
    scenarios = []
    for general in generals:
        chart = build_chart_structure(day_stem, day_branch, make_plate(general.branch, chosen_hour))
        for month in months:
            markers = build_calendar_markers(chart, current_year_branch=current_year_branch,
                                             month_branch=month.branch)
            scenarios.append(CalendarScenario(month, general, solar_months, chart, markers))
    return tuple(scenarios)
