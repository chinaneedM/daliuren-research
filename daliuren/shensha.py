"""Source-bound day and xun markers for an already selected Jinzhen chart."""

from dataclasses import dataclass
from enum import StrEnum

from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, STEM_LODGINGS, Plate
from .structure import BranchPosition, ChartStructure
from .transmissions import HORSE, STEMS

RULESET = "JINZHEN_R1_DAY_AND_XUN_MARKERS"


class MarkerKind(StrEnum):
    DAY_VIRTUE = "日德"
    DAY_HORSE = "日支驿马"
    XUN_DING = "旬丁"
    XUN_HEAD = "旬首"
    XUN_TAIL = "旬尾"


class MarkerSource(StrEnum):
    DAY_STEM = "DAY_STEM"
    DAY_BRANCH = "DAY_BRANCH"
    XUN_DUN = "XUN_DUN"


@dataclass(frozen=True)
class ShenshaMarker:
    kind: MarkerKind
    source: MarkerSource
    reference_symbol: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    source_aliases: tuple[str, ...] = ()


@dataclass(frozen=True)
class ShenshaChart:
    day_stem: str
    day_branch: str
    plate: Plate
    day_virtue: ShenshaMarker
    day_horse: ShenshaMarker
    xun_ding: ShenshaMarker
    xun_head: ShenshaMarker
    xun_tail: ShenshaMarker
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R012", "DLR-C2-R014", "DLR-C2-R015", "DLR-C2-R033")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050", "DLR-OPEN-0085")

    @property
    def markers(self) -> tuple[ShenshaMarker, ...]:
        return self.day_virtue, self.day_horse, self.xun_ding, self.xun_head, self.xun_tail

    def for_heaven(self, branch: str) -> tuple[ShenshaMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(marker for marker in self.markers if marker.position.branch == branch)

    def project(self, branches: tuple[str, ...]) -> tuple[tuple[ShenshaMarker, ...], ...]:
        """Keep the caller's lesson or transmission slots, including repeats."""
        return tuple(self.for_heaven(branch) for branch in branches)


def build_shensha(chart: ChartStructure) -> ShenshaChart:
    """Locate five rule markers and retain their shared underlying palace data."""
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)
    xun_branches = {
        label.xun_dun_stem: label.heaven_branch
        for label in dungan.palaces if label.xun_dun_stem is not None
    }
    stem_index = STEMS.index(chart.day_stem)
    virtue_stem = STEMS[(stem_index + 5) % 10] if stem_index % 2 else chart.day_stem

    def marker(kind: MarkerKind, source: MarkerSource, reference: str, branch: str,
               aliases: tuple[str, ...] = ()) -> ShenshaMarker:
        return ShenshaMarker(
            kind=kind,
            source=source,
            reference_symbol=reference,
            position=chart.project((branch,))[0],
            palace_labels=dungan.for_heaven(branch),
            source_aliases=aliases,
        )

    return ShenshaChart(
        day_stem=chart.day_stem,
        day_branch=chart.day_branch,
        plate=chart.plate,
        day_virtue=marker(MarkerKind.DAY_VIRTUE, MarkerSource.DAY_STEM, chart.day_stem,
                         STEM_LODGINGS[virtue_stem], ("干德",)),
        day_horse=marker(MarkerKind.DAY_HORSE, MarkerSource.DAY_BRANCH, chart.day_branch,
                        HORSE[chart.day_branch]),
        xun_ding=marker(MarkerKind.XUN_DING, MarkerSource.XUN_DUN, "丁", xun_branches["丁"]),
        xun_head=marker(MarkerKind.XUN_HEAD, MarkerSource.XUN_DUN, "甲", xun_branches["甲"],
                        ("仪神",)),
        xun_tail=marker(MarkerKind.XUN_TAIL, MarkerSource.XUN_DUN, "癸", xun_branches["癸"],
                        ("闭口",)),
    )
