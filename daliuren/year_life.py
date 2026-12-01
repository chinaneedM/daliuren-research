"""Jinzhen natal branch, annual age position and explicit input limits."""

from dataclasses import dataclass
from enum import StrEnum

from .foundation import BRANCHES
from .structure import BranchPosition, ChartStructure
from .transmissions import STEMS, shift

RULESET = "JINZHEN_R1_NATAL_AND_ANNUAL_AGE"
CYCLE = tuple((STEMS[i % 10], BRANCHES[i % 12]) for i in range(60))


@dataclass(frozen=True)
class YearPillar:
    stem: str
    branch: str

    def __post_init__(self) -> None:
        if (self.stem, self.branch) not in CYCLE:
            raise ValueError("Expected a valid sexagenary year pillar")

    @property
    def cycle_index(self) -> int:
        return CYCLE.index((self.stem, self.branch))


class AnnualDirection(StrEnum):
    MALE_FORWARD = "MALE_FORWARD"
    FEMALE_REVERSE = "FEMALE_REVERSE"


class AnnualRule(StrEnum):
    JINZHEN_STANDARD = "JINZHEN_STANDARD"
    BIRTH_XUN_COMPARISON = "BIRTH_XUN_COMPARISON"


class DistanceSource(StrEnum):
    ELAPSED_YEARS = "ELAPSED_YEARS"
    YEAR_PILLARS_MOD_60 = "YEAR_PILLARS_MOD_60"
    YEAR_BRANCHES_MOD_12 = "YEAR_BRANCHES_MOD_12"
    SUPPLIED_MOD_12 = "SUPPLIED_MOD_12"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class YearDistance:
    source: DistanceSource
    value: int | None

    @property
    def nominal_age(self) -> int | None:
        if self.source is DistanceSource.ELAPSED_YEARS and self.value is not None:
            return self.value + 1
        return None

    @property
    def mod_12(self) -> int | None:
        return None if self.value is None else self.value % 12

    @property
    def mod_10(self) -> int | None:
        if self.source in (DistanceSource.ELAPSED_YEARS, DistanceSource.YEAR_PILLARS_MOD_60):
            return None if self.value is None else self.value % 10
        return None


@dataclass(frozen=True)
class YearTransmissionMatches:
    branch_slots: tuple[int, ...]
    upper_slots: tuple[int, ...]


@dataclass(frozen=True)
class YearPosition:
    branch: str
    upper: BranchPosition
    heaven_occurrence: BranchPosition
    branch_in_lessons: tuple[int, ...]
    upper_in_lessons: tuple[int, ...]
    landing_palace_in_lesson_sources: tuple[int, ...]

    def match_transmissions(self, branches: tuple[str, str, str]) -> YearTransmissionMatches:
        """Report both roles against one ordered transmission sequence."""
        if len(branches) != 3 or any(branch not in BRANCHES for branch in branches):
            raise ValueError("Expected three ordered transmission branches")
        return YearTransmissionMatches(
            branch_slots=tuple(i for i, branch in enumerate(branches, 1) if branch == self.branch),
            upper_slots=tuple(i for i, branch in enumerate(branches, 1) if branch == self.upper.branch),
        )


@dataclass(frozen=True)
class AnnualCandidate:
    rule: AnnualRule
    direction: AnnualDirection
    stem: str | None
    position: YearPosition | None


@dataclass(frozen=True)
class YearLife:
    birth_year: YearPillar | None
    birth_year_inferred: bool
    birth_xun: int | None  # Zero-based from 甲子旬 to 甲寅旬.
    natal: YearPosition | None
    natal_branch_inferred: bool
    current_year: YearPillar | None
    current_year_branch: str | None
    distance: YearDistance
    annual_candidates: tuple[AnnualCandidate, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R027", "DLR-C2-R028", "DLR-C2-R029", "DLR-C2-R031")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0021", "DLR-OPEN-0056")


def _known_branch(pillar: YearPillar | None, supplied: str | None, label: str) -> str | None:
    if supplied is not None and supplied not in BRANCHES:
        raise ValueError(f"Invalid {label} branch")
    if pillar is None:
        return supplied
    if supplied is not None and supplied != pillar.branch:
        raise ValueError(f"Conflicting {label} branch and pillar")
    return pillar.branch


def _year_distance(
    birth_year: YearPillar | None, current_year: YearPillar | None,
    natal_branch: str | None, current_branch: str | None,
    elapsed_years: int | None, elapsed_mod_12: int | None,
) -> YearDistance:
    if elapsed_years is not None and (type(elapsed_years) is not int or elapsed_years < 0):
        raise ValueError("Elapsed years must be a nonnegative integer")
    if elapsed_mod_12 is not None and (type(elapsed_mod_12) is not int or not 0 <= elapsed_mod_12 < 12):
        raise ValueError("Elapsed years modulo 12 must be an integer in [0, 12)")

    delta_60 = None
    if birth_year is not None and current_year is not None:
        delta_60 = (current_year.cycle_index - birth_year.cycle_index) % 60
    delta_12 = None
    if natal_branch is not None and current_branch is not None:
        delta_12 = (BRANCHES.index(current_branch) - BRANCHES.index(natal_branch)) % 12

    if elapsed_years is not None and delta_60 is not None and elapsed_years % 60 != delta_60:
        raise ValueError("Elapsed years disagree with the supplied year pillars")
    mod_12 = {value % 12 for value in (elapsed_years, elapsed_mod_12, delta_12) if value is not None}
    if len(mod_12) > 1:
        raise ValueError("Elapsed years modulo 12 disagree with the supplied year data")
    if elapsed_years is not None:
        return YearDistance(DistanceSource.ELAPSED_YEARS, elapsed_years)
    if delta_60 is not None:
        return YearDistance(DistanceSource.YEAR_PILLARS_MOD_60, delta_60)
    if delta_12 is not None:
        return YearDistance(DistanceSource.YEAR_BRANCHES_MOD_12, delta_12)
    if elapsed_mod_12 is not None:
        return YearDistance(DistanceSource.SUPPLIED_MOD_12, elapsed_mod_12)
    return YearDistance(DistanceSource.UNKNOWN, None)


def _locate(chart: ChartStructure, branch: str) -> YearPosition:
    upper, heaven = chart.project((chart.plate.heaven_on(branch), branch))
    return YearPosition(
        branch=branch,
        upper=upper,
        heaven_occurrence=heaven,
        branch_in_lessons=tuple(row.lesson.number for row in chart.lessons
                                if row.earth_to_heaven.right == heaven),
        upper_in_lessons=tuple(row.lesson.number for row in chart.lessons
                               if row.earth_to_heaven.right == upper),
        landing_palace_in_lesson_sources=tuple(
            row.lesson.number for row in chart.lessons
            if row.lesson.source_earth_branch == heaven.earth_palace
        ),
    )


def _annual_candidates(
    chart: ChartStructure, distance: YearDistance, birth_xun: int | None,
    directions: tuple[AnnualDirection, ...],
) -> tuple[AnnualCandidate, ...]:
    mod_10, mod_12 = distance.mod_10, distance.mod_12
    candidates = []
    for direction in directions:
        if direction is AnnualDirection.MALE_FORWARD:
            start_stem, start_branch, step = 2, "寅", 1
        else:
            start_stem, start_branch, step = 8, "申", -1
        stem = None if mod_10 is None else STEMS[(start_stem + step * mod_10) % 10]
        for rule in AnnualRule:
            xun_offset = 0 if rule is AnnualRule.JINZHEN_STANDARD else birth_xun
            position = None
            if mod_12 is not None and xun_offset is not None:
                position = _locate(chart, shift(start_branch, step * mod_12 - 2 * xun_offset))
            candidates.append(AnnualCandidate(rule, direction, stem, position))
    return tuple(candidates)


def resolve_year_life(
    chart: ChartStructure, *, birth_year: YearPillar | None = None,
    natal_branch: str | None = None, current_year: YearPillar | None = None,
    current_year_branch: str | None = None, elapsed_years: int | None = None,
    elapsed_mod_12: int | None = None, direction: AnnualDirection | None = None,
) -> YearLife:
    """Resolve explicit year inputs on one chart, with unresolved fields retained.

    Use a common year boundary for the supplied inputs. Elapsed years count
    crossed year boundaries, with nominal age one at zero crossings.
    """
    natal_branch = _known_branch(birth_year, natal_branch, "natal")
    natal_supplied = natal_branch is not None
    current_year_branch = _known_branch(current_year, current_year_branch, "current year")
    distance = _year_distance(birth_year, current_year, natal_branch, current_year_branch,
                              elapsed_years, elapsed_mod_12)
    inferred = birth_year is None and current_year is not None and elapsed_years is not None
    if inferred:
        birth_year = YearPillar(*CYCLE[(current_year.cycle_index - elapsed_years) % 60])
        natal_branch = birth_year.branch
    if natal_branch is None and current_year_branch is not None and distance.mod_12 is not None:
        natal_branch = shift(current_year_branch, -distance.mod_12)
    if current_year_branch is None and natal_branch is not None and distance.mod_12 is not None:
        current_year_branch = shift(natal_branch, distance.mod_12)

    birth_xun = None if birth_year is None else birth_year.cycle_index // 10
    directions = tuple(AnnualDirection) if direction is None else (AnnualDirection(direction),)
    return YearLife(
        birth_year=birth_year,
        birth_year_inferred=inferred,
        birth_xun=birth_xun,
        natal=None if natal_branch is None else _locate(chart, natal_branch),
        natal_branch_inferred=not natal_supplied and natal_branch is not None,
        current_year=current_year,
        current_year_branch=current_year_branch,
        distance=distance,
        annual_candidates=_annual_candidates(chart, distance, birth_xun, directions),
    )
