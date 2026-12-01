"""Day-stem 游都 and 鲁都, with explicit text-dependent rule alternatives."""

from dataclasses import dataclass
from enum import StrEnum

from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .structure import BranchPosition, ChartStructure
from .transmissions import STEMS, shift

RULESET = "R1_DAY_STEM_YOUDU_LUDU"
DAQUAN_CUNYAN = dict(zip(STEMS, "丑子寅巳申丑子寅巳申"))
# 翠雨歌 digital text says 子庚子位, not 乙庚子位. Keep 乙 unknown.
CUIYU_RECORDED = dict(zip(STEMS, ("丑", None, "亥", "辰", "申", "丑", "子", "亥", "辰", "申")))


class DuRule(StrEnum):
    DAQUAN_CUNYAN = "DAQUAN_CUNYAN"
    CUIYU_DIGITAL_LITERAL = "CUIYU_DIGITAL_LITERAL"


class DuKind(StrEnum):
    YOUDU = "游都"
    LUDU = "鲁都"


@dataclass(frozen=True)
class DuMarker:
    kind: DuKind
    reference_day_stem: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel


@dataclass(frozen=True)
class DuCandidate:
    rule: DuRule
    witness_ids: tuple[str, ...]
    youdu: DuMarker | None
    ludu: DuMarker | None
    note: str | None = None

    @property
    def markers(self) -> tuple[DuMarker, ...]:
        return tuple(item for item in (self.youdu, self.ludu) if item is not None)

    def for_heaven(self, branch: str) -> tuple[DuMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(item for item in self.markers if item.position.branch == branch)

    def project(self, branches: tuple[str, ...]) -> tuple[tuple[DuMarker, ...], ...]:
        return tuple(self.for_heaven(branch) for branch in branches)


@dataclass(frozen=True)
class DuChart:
    day_stem: str
    plate: Plate
    primary: DuCandidate
    alternative: DuCandidate
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R012",)
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050",)

    @property
    def candidates(self) -> tuple[DuCandidate, DuCandidate]:
        return self.primary, self.alternative


def build_du_markers(chart: ChartStructure) -> DuChart:
    """Return a complete rule and a separate, partially resolved text witness.

    Primary denotes the implemented complete reference table, not historical
    superiority. An unknown literal reading stays unknown; no fallback to
    another witness, and no mixing of primary and alternative positions.
    """
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)

    def marker(kind, branch):
        return DuMarker(kind, chart.day_stem, chart.project((branch,))[0],
                        dungan.for_heaven(branch))

    def candidate(rule, branch, witnesses, note=None):
        if branch is None:
            return DuCandidate(rule, witnesses, None, None, note)
        return DuCandidate(rule, witnesses, marker(DuKind.YOUDU, branch),
                           marker(DuKind.LUDU, shift(branch, 6)), note)

    return DuChart(
        chart.day_stem, chart.plate,
        candidate(DuRule.DAQUAN_CUNYAN, DAQUAN_CUNYAN[chart.day_stem],
                  ("DLR-WIT-0561", "DLR-WIT-0562")),
        candidate(DuRule.CUIYU_DIGITAL_LITERAL, CUIYU_RECORDED[chart.day_stem],
                  ("DLR-WIT-0563",),
                  "Digital text reads 子庚子位; 乙 is not explicit."
                  if chart.day_stem == "乙" else None),
    )
