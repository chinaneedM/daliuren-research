"""Seasonal five-element states and explicit heaven/earth references.

Jinzhen pp103-106; C1 R051/R052. The full late-month earth profile is
a sensitivity hypothesis, not a determined seasonal transition rule.
"""
from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarScenario
from .foundation import BRANCHES, Plate
from .generals import GENERATES, build_general_plate
from .lifecycle import LifeStage, StageAtBranch, life_stage_at
from .seasonal_markers import Season, resolve_month_season
from .structure import BranchPosition, ChartStructure
from .transmissions import ELEMENT, OVERCOMES

RULESET = "R1_EXPLICIT_SEASONAL_AND_PLATE_STRENGTH"
SEASON_ELEMENTS = dict(zip(Season, ("wood", "fire", "metal", "water")))
ELEMENTS = tuple(GENERATES)
EARTH_MONTHS = frozenset("辰未戌丑")
RETURN_ELEMENTS = dict(zip(Season, ("metal", "water", "wood", "fire")))
UPWARD_STAGES = frozenset((LifeStage.GROWTH, LifeStage.BATH, LifeStage.PEAK,
                          LifeStage.ILLNESS, LifeStage.DEATH, LifeStage.TOMB,
                          LifeStage.EXTINCTION))
DOWNWARD_STAGES = frozenset((LifeStage.GROWTH, LifeStage.BATH, LifeStage.ILLNESS,
                            LifeStage.TOMB, LifeStage.EXTINCTION))


class ElementRelation(StrEnum):
    SAME = "比和"
    REFERENCE_GENERATES_TARGET = "参照生对象"
    TARGET_GENERATES_REFERENCE = "对象生参照"
    REFERENCE_OVERCOMES_TARGET = "参照克对象"
    TARGET_OVERCOMES_REFERENCE = "对象克参照"


class Strength(StrEnum):
    WANG = "旺"
    XIANG = "相"
    XIU = "休"
    QIU = "囚"
    SI = "死"


class SeasonalRule(StrEnum):
    MAIN_SEASON = "MAIN_SEASON_THREE_MONTHS"
    EARTH_MONTH_HYPOTHESIS = "EARTH_WHOLE_MONTH_SENSITIVITY"


def element_relation(reference: str, target: str) -> ElementRelation:
    """Direction is always from the named reference to the named target."""
    if reference not in ELEMENTS or target not in ELEMENTS:
        raise ValueError("Expected two five-element identifiers")
    if reference == target:
        return ElementRelation.SAME
    if GENERATES[reference] == target:
        return ElementRelation.REFERENCE_GENERATES_TARGET
    if GENERATES[target] == reference:
        return ElementRelation.TARGET_GENERATES_REFERENCE
    if OVERCOMES[reference] == target:
        return ElementRelation.REFERENCE_OVERCOMES_TARGET
    return ElementRelation.TARGET_OVERCOMES_REFERENCE


def seasonal_strength(ruling_element: str, target_element: str) -> Strength:
    """Five mutually exclusive states, relative to a supplied ruling element."""
    return {
        ElementRelation.SAME: Strength.WANG,
        ElementRelation.REFERENCE_GENERATES_TARGET: Strength.XIANG,
        ElementRelation.TARGET_GENERATES_REFERENCE: Strength.XIU,
        ElementRelation.TARGET_OVERCOMES_REFERENCE: Strength.QIU,
        ElementRelation.REFERENCE_OVERCOMES_TARGET: Strength.SI,
    }[element_relation(ruling_element, target_element)]


@dataclass(frozen=True)
class SeasonalProfile:
    rule: SeasonalRule
    ruling_element: str | None
    is_sensitivity_hypothesis: bool

    def for_element(self, element: str) -> Strength | None:
        if element not in ELEMENTS:
            raise ValueError("Expected a five-element identifier")
        return None if self.ruling_element is None else seasonal_strength(self.ruling_element, element)

    def for_symbol(self, symbol: str) -> Strength | None:
        if symbol not in ELEMENT:
            raise ValueError("Expected a stem or branch")
        return self.for_element(ELEMENT[symbol])


@dataclass(frozen=True)
class DirectionalObservation:
    reference_symbol: str
    target_branch: str
    relation: ElementRelation
    lifecycle: StageAtBranch
    listed_phase: bool


def observe(reference_symbol: str, target_branch: str, *, upward: bool
            ) -> DirectionalObservation:
    if reference_symbol not in ELEMENT or target_branch not in BRANCHES:
        raise ValueError("Expected a reference stem/branch and target branch")
    reference_element = ELEMENT[reference_symbol]
    phase = life_stage_at(reference_element, target_branch)
    return DirectionalObservation(reference_symbol, target_branch,
                                  element_relation(reference_element, ELEMENT[target_branch]),
                                  phase, phase.stage in (UPWARD_STAGES if upward else DOWNWARD_STAGES))


@dataclass(frozen=True)
class StrengthPosition:
    position: BranchPosition
    general_name: str
    main_season: Strength | None
    earth_month_hypothesis: Strength | None
    earth_to_heaven: DirectionalObservation
    heaven_to_earth: DirectionalObservation
    day_stem_to_heaven: DirectionalObservation
    day_branch_to_heaven: DirectionalObservation
    is_day_lu: bool


@dataclass(frozen=True)
class LessonStrength:
    number: int
    position: StrengthPosition
    upward: DirectionalObservation
    downward: DirectionalObservation
    first_lesson_day_lu: bool

    @property
    def p105_upward_phase_or_lu(self) -> bool:
        """A source-listed feature, not an instruction to discard other attributes."""
        return self.upward.listed_phase or self.first_lesson_day_lu


@dataclass(frozen=True)
class StrengthChart:
    day_stem: str
    day_branch: str
    plate: Plate
    month_branch: str | None
    season: Season | None
    primary: SeasonalProfile
    sensitivity: SeasonalProfile
    positions: tuple[StrengthPosition, ...]
    lessons: tuple[LessonStrength, ...]
    return_element: str | None
    ruleset: str = RULESET
    source_pages: tuple[int, ...] = (103, 104, 105, 106)
    rule_ids: tuple[str, ...] = ("DLR-C1-R051", "DLR-C1-R052")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0033", "DLR-OPEN-0043")

    def for_heaven(self, branch: str) -> StrengthPosition:
        return self.positions[BRANCHES.index(branch)]

    def project(self, branches: tuple[str, ...]) -> tuple[StrengthPosition, ...]:
        return tuple(self.for_heaven(branch) for branch in branches)


def build_strength(chart: ChartStructure, *, month_branch: str | None = None,
                   season: Season | None = None) -> StrengthChart:
    """Do not collapse seasonal strength, palace relation, lifecycle or void.

    A known season supports the primary profile, while missing month means
    the whole-earth-month sensitivity profile cannot be selected.
    """
    _, season = resolve_month_season(month_branch, season)
    main = SEASON_ELEMENTS.get(season)
    primary = SeasonalProfile(SeasonalRule.MAIN_SEASON, main, False)
    alternate = None if month_branch is None else ("earth" if month_branch in EARTH_MONTHS else main)
    sensitivity = SeasonalProfile(SeasonalRule.EARTH_MONTH_HYPOTHESIS, alternate, True)
    generals = build_general_plate(chart.day_stem, chart.day_branch, chart.plate)
    positions = tuple(StrengthPosition(
        position=p,
        general_name=generals.for_heaven(p.branch).display_name,
        main_season=primary.for_symbol(p.branch),
        earth_month_hypothesis=sensitivity.for_symbol(p.branch),
        earth_to_heaven=observe(p.earth_palace, p.branch, upward=True),
        heaven_to_earth=observe(p.branch, p.earth_palace, upward=False),
        day_stem_to_heaven=observe(chart.day_stem, p.branch, upward=True),
        day_branch_to_heaven=observe(chart.day_branch, p.branch, upward=True),
        is_day_lu=p == chart.day_lu,
    ) for p in chart.project(BRANCHES))
    lessons = []
    for row in chart.lessons:
        l = row.lesson
        p = positions[BRANCHES.index(l.upper_branch)]
        # First lesson compares the stem itself, not the element of its lodging.
        up = observe(l.lower_display, l.upper_branch, upward=True)
        lessons.append(LessonStrength(l.number, p, up, p.heaven_to_earth,
                                      l.number == 1 and p.is_day_lu))
    return StrengthChart(chart.day_stem, chart.day_branch, chart.plate, month_branch, season,
                         primary, sensitivity, positions, tuple(lessons),
                         RETURN_ELEMENTS.get(season))


def strength_for_scenario(scenario: CalendarScenario) -> StrengthChart:
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_strength(scenario.chart, month_branch=scenario.month_term.branch)
