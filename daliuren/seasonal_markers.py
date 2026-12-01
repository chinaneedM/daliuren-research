"""Month virtue and seasonal markers, preserving stem/branch and source differences."""
from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarScenario
from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, STEM_LODGINGS, Plate
from .structure import BranchPosition, ChartStructure

RULESET = "R1_MONTH_VIRTUE_SEASONAL_MARKERS"
MONTHS = "寅卯辰巳午未申酉戌亥子丑"
VIRTUE_STEMS = "丙甲壬庚" * 3


class Season(StrEnum):
    SPRING = "春"
    SUMMER = "夏"
    AUTUMN = "秋"
    WINTER = "冬"


def resolve_month_season(month_branch: str | None, season: Season | None
                         ) -> tuple[int | None, Season | None]:
    """Resolve a traditional month index and season without guessing missing inputs."""
    if month_branch is not None and month_branch not in BRANCHES:
        raise ValueError("Expected a selected month branch")
    if season is not None and not isinstance(season, Season):
        raise ValueError("Expected a Season or None")
    m = None if month_branch is None else MONTHS.index(month_branch)
    inferred = None if m is None else tuple(Season)[m // 3]
    if season is not None and inferred is not None and season != inferred:
        raise ValueError("Season conflicts with selected month branch")
    return m, season if season is not None else inferred


class SeasonalKind(StrEnum):
    MONTH_VIRTUE = "月德"
    HEAVEN_JOY = "天喜"
    TRAVEL_GUIDE = "游神（指南、金针）"
    TRAVEL_DAQUAN = "游神（大全）"


@dataclass(frozen=True)
class SeasonalMarker:
    kind: SeasonalKind
    reference: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    witness_ids: tuple[str, ...]
    intrinsic_stem: str | None = None


@dataclass(frozen=True)
class VirtueTextVariant:
    month_branch: str
    recorded_symbol: str
    witness_id: str
    status: str = "UNRESOLVED_GLYPH_NOT_PROJECTED"


@dataclass(frozen=True)
class SeasonalChart:
    plate: Plate
    month_branch: str | None
    season: Season | None
    month_virtue: SeasonalMarker | None
    heaven_joy: SeasonalMarker | None
    travel_guide: SeasonalMarker | None
    travel_daquan: SeasonalMarker | None
    recorded_variants: tuple[VirtueTextVariant, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R012",)
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0055", "DLR-OPEN-0050", "DLR-OPEN-0088")

    @property
    def common_markers(self) -> tuple[SeasonalMarker, ...]:
        return tuple(x for x in (self.month_virtue, self.heaven_joy) if x is not None)

    def markers(self, *, travel_rule: SeasonalKind) -> tuple[SeasonalMarker, ...]:
        """Choose one travel rule; do not flatten two alternatives into one chart."""
        if travel_rule not in (SeasonalKind.TRAVEL_GUIDE, SeasonalKind.TRAVEL_DAQUAN):
            raise ValueError("Expected a travel-spirit ruleset")
        item = self.travel_guide if travel_rule == SeasonalKind.TRAVEL_GUIDE else self.travel_daquan
        return self.common_markers + (() if item is None else (item,))

    def for_heaven(self, branch: str, *, travel_rule: SeasonalKind) -> tuple[SeasonalMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(x for x in self.markers(travel_rule=travel_rule) if x.position.branch == branch)

    def project(self, branches: tuple[str, ...], *, travel_rule: SeasonalKind):
        return tuple(self.for_heaven(b, travel_rule=travel_rule) for b in branches)


def build_seasonal_markers(chart: ChartStructure, *, month_branch: str | None = None,
                           season: Season | None = None) -> SeasonalChart:
    """The selected month is a branch, not month general or a guessed lunar month.

    Season may be explicitly given when month is unknown. With both inputs,
    require the same traditional three-month grouping. Month virtue remains
    unknown without month branch, even if season is available.
    """
    m, season = resolve_month_season(month_branch, season)
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, reference, branch, witnesses, stem=None):
        return SeasonalMarker(kind, reference, chart.project((branch,))[0],
                              dungan.for_heaven(branch), witnesses, stem)

    virtue = None
    variants = ()
    if m is not None:
        stem = VIRTUE_STEMS[m]
        virtue = marker(SeasonalKind.MONTH_VIRTUE, month_branch, STEM_LODGINGS[stem],
                        ("DLR-WIT-0564", "DLR-WIT-0128"), stem)
        # The four-cycle digital table begins 己; the first slot recurs
        # at months 1,5,9. Preserve literal glyph only, not a rival algorithm.
        if m % 4 == 0:
            variants = (VirtueTextVariant(month_branch, "己", "DLR-WIT-0565"),)
    joy = guide = daquan = None
    if season is not None:
        i = tuple(Season).index(season)
        joy = marker(SeasonalKind.HEAVEN_JOY, season.value, "戌丑辰未"[i], ("DLR-WIT-0565",))
        guide = marker(SeasonalKind.TRAVEL_GUIDE, season.value, "丑子亥戌"[i],
                       ("DLR-WIT-0564", "DLR-WIT-0367"))
        daquan = marker(SeasonalKind.TRAVEL_DAQUAN, season.value, "丑子戌亥"[i],
                        ("DLR-WIT-0565",))
    return SeasonalChart(chart.plate, month_branch, season, virtue, joy, guide, daquan, variants)


def seasonal_for_scenario(scenario: CalendarScenario) -> SeasonalChart:
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_seasonal_markers(scenario.chart, month_branch=scenario.month_term.branch)
