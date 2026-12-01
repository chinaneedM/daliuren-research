"""Jinzhen p246 monthly and seasonal markers, with partial text variants."""
from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarScenario, SIX_BREAK
from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .seasonal_markers import Season, resolve_month_season
from .structure import BranchPosition, ChartStructure
from .transmissions import shift

RULESET = "JINZHEN_P246_MONTH_SEASON_MARKERS_R1"


class BindingKind(StrEnum):
    HANGING_CORD = "悬索"
    LONG_CORD = "长绳"
    SILK = "丝麻"
    TWIST = "绞神"
    HOOK = "勾神"


class BindingSource(StrEnum):
    MONTH = "MONTH_BRANCH"
    SEASON = "SEASON"


@dataclass(frozen=True)
class BindingMarker:
    kind: BindingKind
    source: BindingSource
    reference: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    derived_from: BindingKind | None = None
    aliases: tuple[str, ...] = ()


@dataclass(frozen=True)
class RecordedReading:
    """One attested fragment, never a completed alternate rule."""
    month_branch: str
    kind: BindingKind
    recorded_branch: str
    witness_id: str
    note: str


@dataclass(frozen=True)
class BindingGroup:
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    markers: tuple[BindingMarker, ...]


@dataclass(frozen=True)
class BindingHits:
    """Known hits in a caller-defined scope, not prediction weights."""
    groups: tuple[BindingGroup, ...]
    unknown_kinds: tuple[BindingKind, ...]

    @property
    def label_count(self) -> int:
        return sum(len(group.markers) for group in self.groups)

    @property
    def position_count(self) -> int:
        return len(self.groups)


@dataclass(frozen=True)
class BindingChart:
    plate: Plate
    month_branch: str | None
    season: Season | None
    hanging_cord: BindingMarker | None
    long_cord: BindingMarker | None
    silk: BindingMarker | None
    twist: BindingMarker | None
    hook: BindingMarker | None
    recorded_readings: tuple[RecordedReading, ...]
    ruleset: str = RULESET
    source_id: str = "DLR-SRC-0001"
    source_page: int = 246
    rule_ids: tuple[str, ...] = ("DLR-C2-R012", "DLR-C2-R013")
    issue_ids: tuple[str, ...] = (
        "DLR-OPEN-0050", "DLR-OPEN-0094", "DLR-OPEN-0096", "DLR-OPEN-0097",
    )

    @property
    def markers(self) -> tuple[BindingMarker, ...]:
        return tuple(x for x in (self.hanging_cord, self.long_cord, self.silk,
                                 self.twist, self.hook) if x is not None)

    @property
    def unknown_kinds(self) -> tuple[BindingKind, ...]:
        present = {x.kind for x in self.markers}
        return tuple(kind for kind in BindingKind if kind not in present)

    def for_heaven(self, branch: str) -> tuple[BindingMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(x for x in self.markers if x.position.branch == branch)

    def project(self, branches: tuple[str, ...]) -> tuple[tuple[BindingMarker, ...], ...]:
        return tuple(self.for_heaven(branch) for branch in branches)

    @property
    def groups(self) -> tuple[BindingGroup, ...]:
        groups = []
        for branch in BRANCHES:
            items = self.for_heaven(branch)
            if items:
                groups.append(BindingGroup(items[0].position, items[0].palace_labels, items))
        return tuple(groups)

    def hits(self, branches: tuple[str, ...]) -> BindingHits:
        scope = frozenset(branches)
        if not scope.issubset(BRANCHES):
            raise ValueError("Expected earthly branches")
        return BindingHits(tuple(group for group in self.groups if group.position.branch in scope),
                           self.unknown_kinds)


def _readings(month_branch: str | None) -> tuple[RecordedReading, ...]:
    """Only the observations already archived in SESSION-0383."""
    rows = {
        "申": ((BindingKind.TWIST, "卯", "0432", "month-table reading"),
               (BindingKind.HOOK, "酉", "0432", "month-table reading")),
        "酉": ((BindingKind.TWIST, "戌", "0432", "month-table reading"),
               (BindingKind.TWIST, "酉", "0432", "additional repeated glyph"),
               (BindingKind.HOOK, "辰", "0432", "month-table reading"),
               (BindingKind.TWIST, "戌", "0433", "eighth-month example; reference wording unresolved"),
               (BindingKind.HOOK, "辰", "0433", "eighth-month example; reference wording unresolved")),
        "戌": ((BindingKind.TWIST, "巳", "0432", "month-table reading"),
               (BindingKind.HOOK, "亥", "0432", "month-table reading"),
               (BindingKind.HANGING_CORD, "卯", "0432", "same glyph as long cord"),
               (BindingKind.LONG_CORD, "卯", "0432", "same glyph as hanging cord")),
    }
    return tuple(RecordedReading(month_branch, kind, branch, "DLR-WIT-" + witness, note)
                 for kind, branch, witness, note in rows.get(month_branch, ()))


def build_binding_markers(chart: ChartStructure, *, month_branch: str | None = None,
                          season: Season | None = None) -> BindingChart:
    """Project the named Jinzhen candidate without completing other texts.

    The six-break table is shared with the existing calendar marker (not a
    second algorithm). The two opposite pairs carry explicit parent kinds.
    """
    m, season = resolve_month_season(month_branch, season)
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, source, reference, branch, parent=None, aliases=()):
        return BindingMarker(kind, source, reference, chart.project((branch,))[0],
                             dungan.for_heaven(branch), parent, aliases)

    hanging = long = silk = twist = hook = None
    if m is not None:
        h = "卯子酉午"[m % 4]
        t = SIX_BREAK[month_branch]
        hanging = marker(BindingKind.HANGING_CORD, BindingSource.MONTH, month_branch, h)
        long = marker(BindingKind.LONG_CORD, BindingSource.MONTH, month_branch, shift(h, 6),
                      BindingKind.HANGING_CORD)
        twist = marker(BindingKind.TWIST, BindingSource.MONTH, month_branch, t,
                       aliases=("月破（金针p246称法）",))
        hook = marker(BindingKind.HOOK, BindingSource.MONTH, month_branch, shift(t, 6),
                      BindingKind.TWIST)
    if season is not None:
        silk = marker(BindingKind.SILK, BindingSource.SEASON, season.value,
                      "卯午酉子"[tuple(Season).index(season)])
    return BindingChart(chart.plate, month_branch, season, hanging, long, silk, twist, hook,
                        _readings(month_branch))


def bindings_for_scenario(scenario: CalendarScenario) -> BindingChart:
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_binding_markers(scenario.chart, month_branch=scenario.month_term.branch)
