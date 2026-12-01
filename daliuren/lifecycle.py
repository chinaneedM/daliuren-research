"""Jinzhen five-element lifecycle, day prosperity and source-bound blade positions."""

from dataclasses import dataclass
from enum import StrEnum

from .foundation import BRANCHES, STEM_LODGINGS, Plate
from .structure import BranchPosition, ChartStructure
from .transmissions import ELEMENT, STEMS, shift

RULESET = "JINZHEN_R1_FORWARD_FIVE_ELEMENT_LIFECYCLE"
GROWTH_START = {"wood": "亥", "fire": "寅", "earth": "申", "metal": "巳", "water": "申"}
YANG_BLADE = dict(zip(STEMS[::2], "卯午午酉子"))


class LifeStage(StrEnum):
    GROWTH = "长生"
    BATH = "沐浴"
    CROWN = "冠带"
    OFFICE = "临官"
    PEAK = "帝旺"
    DECLINE = "衰"
    ILLNESS = "病"
    DEATH = "死"
    TOMB = "墓"
    EXTINCTION = "绝"
    FETUS = "胎"
    NURTURE = "养"


STAGES = tuple(LifeStage)


@dataclass(frozen=True)
class StageAtBranch:
    reference_element: str
    target_branch: str
    stage: LifeStage
    extra_earth_fetus_candidate: bool


def life_stage_at(reference_element: str, target_branch: str) -> StageAtBranch:
    """Look up a branch in a forward five-element cycle."""
    if reference_element not in GROWTH_START:
        raise ValueError("Expected a supported five-element reference")
    target_index = BRANCHES.index(target_branch)
    start_index = BRANCHES.index(GROWTH_START[reference_element])
    return StageAtBranch(
        reference_element,
        target_branch,
        STAGES[(target_index - start_index) % len(STAGES)],
        reference_element == "earth" and target_branch == "子",
    )


class BladeRule(StrEnum):
    P9_YIN_WITHOUT_BLADE = "JINZHEN_P9_YIN_WITHOUT_BLADE"
    P102_103_YIN_LODGING = "JINZHEN_P102_103_YIN_LODGING"


@dataclass(frozen=True)
class BladeCandidate:
    rule: BladeRule
    position: BranchPosition | None


@dataclass(frozen=True)
class LifeCyclePosition:
    heaven_position: BranchPosition
    day_stem_to_heaven: StageAtBranch
    day_branch_to_heaven: StageAtBranch
    heaven_to_earth: StageAtBranch


@dataclass(frozen=True)
class LifeCycleChart:
    day_stem: str
    day_branch: str
    plate: Plate
    day_lu: BranchPosition
    day_wang: BranchPosition
    blade_candidates: tuple[BladeCandidate, BladeCandidate]
    positions: tuple[LifeCyclePosition, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = (
        "DLR-C1-R048", "DLR-C1-R049", "DLR-C1-R050", "DLR-C1-R051",
    )
    issue_ids: tuple[str, ...] = (
        "DLR-OPEN-0007", "DLR-OPEN-0032", "DLR-OPEN-0033", "DLR-OPEN-0043",
        "DLR-OPEN-0068",
    )

    @property
    def is_wang_lu(self) -> bool:
        return self.day_lu.branch == self.day_wang.branch

    def for_heaven(self, branch: str) -> LifeCyclePosition:
        return self.positions[BRANCHES.index(branch)]

    def project(self, branches: tuple[str, ...]) -> tuple[LifeCyclePosition, ...]:
        """Return stages in the caller's lesson or transmission order."""
        return tuple(self.for_heaven(branch) for branch in branches)


def build_lifecycle(chart: ChartStructure) -> LifeCycleChart:
    """Extend a chart structure with three explicit phase references."""
    stem_element = ELEMENT[chart.day_stem]
    branch_element = ELEMENT[chart.day_branch]
    heaven_positions = chart.project(BRANCHES)
    positions = tuple(
        LifeCyclePosition(
            heaven_position=heaven,
            day_stem_to_heaven=life_stage_at(stem_element, heaven.branch),
            day_branch_to_heaven=life_stage_at(branch_element, heaven.branch),
            heaven_to_earth=life_stage_at(ELEMENT[heaven.branch], heaven.earth_palace),
        )
        for heaven in heaven_positions
    )
    day_wang = shift(GROWTH_START[stem_element], STAGES.index(LifeStage.PEAK))
    yang_blade = YANG_BLADE.get(chart.day_stem)
    volume_two_blade = yang_blade or STEM_LODGINGS[chart.day_stem]
    return LifeCycleChart(
        day_stem=chart.day_stem,
        day_branch=chart.day_branch,
        plate=chart.plate,
        day_lu=chart.day_lu,
        day_wang=heaven_positions[BRANCHES.index(day_wang)],
        blade_candidates=(
            BladeCandidate(
                BladeRule.P9_YIN_WITHOUT_BLADE,
                heaven_positions[BRANCHES.index(yang_blade)] if yang_blade is not None else None,
            ),
            BladeCandidate(BladeRule.P102_103_YIN_LODGING,
                           heaven_positions[BRANCHES.index(volume_two_blade)]),
        ),
        positions=positions,
    )
