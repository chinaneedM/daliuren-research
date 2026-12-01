"""Jinzhen branch relations and 日禄, with explicit lesson and plate positions."""

from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum

from .foundation import BRANCHES, Lesson, Plate, build_four_lessons, make_plate
from .transmissions import PUNISH_NEXT, STEMS, validate_day

RULESET = "JINZHEN_R1_BRANCH_RELATIONS_DAY_LU"
DAY_LU = dict(zip(STEMS, "寅卯巳午巳午申酉亥子"))
BREAK_PAIRS = frozenset(
    frozenset(pair) for pair in ("子酉", "丑辰", "寅亥", "卯午", "巳申", "未戌")
)
SELF_PUNISHING = frozenset(branch for branch, following in PUNISH_NEXT.items() if branch == following)
THREE_PUNISHMENTS = (tuple("寅巳申"), tuple("丑戌未"))


class PairRelation(StrEnum):
    HARMONY = "六合"
    CLASH = "六冲"
    HARM = "六害"
    BREAK = "六破"


@dataclass(frozen=True)
class BranchRelations:
    symmetric: tuple[PairRelation, ...]
    punishment_arrows: tuple[tuple[str, str], ...]


def branch_relations(left: str, right: str) -> BranchRelations:
    """Compare two branches, retaining all symmetric relations and ordered 刑."""
    left_index, right_index = BRANCHES.index(left), BRANCHES.index(right)
    symmetric = []
    if (left_index + right_index) % 12 == 1:
        symmetric.append(PairRelation.HARMONY)
    if (left_index - right_index) % 12 == 6:
        symmetric.append(PairRelation.CLASH)
    if (left_index + right_index) % 12 == 7:
        symmetric.append(PairRelation.HARM)
    if frozenset((left, right)) in BREAK_PAIRS:
        symmetric.append(PairRelation.BREAK)

    arrows = []
    if PUNISH_NEXT[left] == right:
        arrows.append((left, right))
    if left != right and PUNISH_NEXT[right] == left:
        arrows.append((right, left))
    return BranchRelations(tuple(symmetric), tuple(arrows))


@dataclass(frozen=True)
class ThreeHarmony:
    members: tuple[str, str, str]
    center: str
    element: str


THREE_HARMONIES = (
    ThreeHarmony(("申", "子", "辰"), "子", "water"),
    ThreeHarmony(("亥", "卯", "未"), "卯", "wood"),
    ThreeHarmony(("寅", "午", "戌"), "午", "fire"),
    ThreeHarmony(("巳", "酉", "丑"), "酉", "metal"),
)


@dataclass(frozen=True)
class BranchGroups:
    three_harmonies: tuple[ThreeHarmony, ...]
    three_punishments: tuple[tuple[str, ...], ...]
    self_punishing_branches_present: frozenset[str]
    four_earth_branches_present: bool


def find_branch_groups(branches: Iterable[str]) -> BranchGroups:
    """Find complete member sets within the supplied scope, irrespective of order."""
    members = frozenset(branches)
    if not members.issubset(BRANCHES):
        raise ValueError("Branch groups require earthly branches")
    return BranchGroups(
        three_harmonies=tuple(group for group in THREE_HARMONIES if members.issuperset(group.members)),
        three_punishments=tuple(group for group in THREE_PUNISHMENTS if members.issuperset(group)),
        self_punishing_branches_present=members & SELF_PUNISHING,
        four_earth_branches_present=members.issuperset("辰戌丑未"),
    )


class PlateSide(StrEnum):
    EARTH = "EARTH"
    HEAVEN = "HEAVEN"


@dataclass(frozen=True)
class BranchPosition:
    side: PlateSide
    branch: str
    earth_palace: str


@dataclass(frozen=True)
class PositionComparison:
    left: BranchPosition
    right: BranchPosition

    @property
    def relations(self) -> BranchRelations:
        return branch_relations(self.left.branch, self.right.branch)

    @property
    def same_position(self) -> bool:
        return self.left == self.right

    @property
    def same_palace(self) -> bool:
        return self.left.earth_palace == self.right.earth_palace


@dataclass(frozen=True)
class LessonComparison:
    lesson: Lesson
    earth_to_heaven: PositionComparison


@dataclass(frozen=True)
class ChartStructure:
    day_stem: str
    day_branch: str
    plate: Plate
    day_lu: BranchPosition
    lessons: tuple[LessonComparison, ...]
    lodging_to_day_earth: PositionComparison
    first_to_third_heaven: PositionComparison
    first_heaven_to_day_earth: PositionComparison
    third_heaven_to_lodging: PositionComparison
    lesson_upper_groups: BranchGroups
    lesson_printed_branch_groups: BranchGroups
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = (
        "DLR-C1-R036", "DLR-C1-R037", "DLR-C1-R038", "DLR-C1-R039",
        "DLR-C1-R040", "DLR-C1-R041", "DLR-C1-R042", "DLR-C1-R043", "DLR-C1-R049",
    )
    issue_ids: tuple[str, ...] = (
        "DLR-OPEN-0008", "DLR-OPEN-0031", "DLR-OPEN-0032", "DLR-OPEN-0042",
    )

    def project(self, branches: tuple[str, ...]) -> tuple[BranchPosition, ...]:
        """Locate a caller-selected sequence, with its order and repeats."""
        return tuple(
            BranchPosition(PlateSide.HEAVEN, branch, self.plate.earth_under(branch))
            for branch in branches
        )


def build_chart_structure(day_stem: str, day_branch: str, plate: Plate, *,
                          ruleset: str = RULESET) -> ChartStructure:
    if ruleset != RULESET:
        raise ValueError("Unknown or not implemented structure ruleset")
    validate_day(day_stem, day_branch)
    if plate != make_plate(plate.month_general, plate.chosen_hour):
        raise ValueError("Inconsistent plate offset")

    lessons = build_four_lessons(day_stem, day_branch, plate)
    comparisons = []
    for lesson in lessons:
        palace = lesson.source_earth_branch
        lower = BranchPosition(PlateSide.EARTH, palace, palace)
        upper = BranchPosition(PlateSide.HEAVEN, lesson.upper_branch, palace)
        comparisons.append(LessonComparison(lesson, PositionComparison(lower, upper)))

    first = comparisons[0].earth_to_heaven
    third = comparisons[2].earth_to_heaven
    upper_branches = tuple(lesson.upper_branch for lesson in lessons)
    printed_lower_branches = tuple(lesson.lower_display for lesson in lessons[1:])
    lu_branch = DAY_LU[day_stem]
    return ChartStructure(
        day_stem=day_stem,
        day_branch=day_branch,
        plate=plate,
        day_lu=BranchPosition(PlateSide.HEAVEN, lu_branch, plate.earth_under(lu_branch)),
        lessons=tuple(comparisons),
        lodging_to_day_earth=PositionComparison(first.left, third.left),
        first_to_third_heaven=PositionComparison(first.right, third.right),
        first_heaven_to_day_earth=PositionComparison(first.right, third.left),
        third_heaven_to_lodging=PositionComparison(third.right, first.left),
        lesson_upper_groups=find_branch_groups(upper_branches),
        lesson_printed_branch_groups=find_branch_groups(upper_branches + printed_lower_branches),
    )
