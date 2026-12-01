"""Explicit compound course conditions; no predictive interpretation."""
from dataclasses import dataclass

from .course_features import build_course_features, OrderedFeatures
from .dungan import build_dungan_plate
from .foundation import Plate, STEM_LODGINGS
from .generals import GENERAL_ELEMENTS, GENERATES, build_general_plate
from .lifecycle import LifeStage, life_stage_at
from .strength import ElementRelation, element_relation
from .structure import ChartStructure
from .transmissions import ELEMENT, overcomes

RULESET = "R1_COMPOUND_COURSE_CONDITIONS"


@dataclass(frozen=True)
class StemBranchFeatures:
    stem_upper: str
    branch_upper: str
    own_generation: bool
    cross_generation: bool
    own_overcoming: bool
    cross_overcoming: bool
    own_drain: bool
    cross_drain: bool
    literal_double_stem_drain: bool
    both_growth: bool
    branch_over_stem: bool
    stem_lodging_over_branch: bool
    lower_generates_upper: tuple[bool, ...]
    upper_generates_lower: tuple[bool, ...]
    lower_overcomes_upper: tuple[bool, ...]
    upper_overcomes_lower: tuple[bool, ...]
    head_tail_on_first_third: bool

    @property
    def all_lower_generates(self) -> bool:
        return all(self.lower_generates_upper)

    @property
    def all_upper_generates(self) -> bool:
        return all(self.upper_generates_lower)


@dataclass(frozen=True)
class InitialFeatures:
    ordered: OrderedFeatures
    general_name: str
    general_element: str
    earth_to_initial: ElementRelation
    general_to_initial: ElementRelation
    initial_to_day: ElementRelation
    earth_to_day: ElementRelation
    xun_head_slots: tuple[int, ...]
    xun_tail_slots: tuple[int, ...]
    xun_head_initial_noble: bool
    two_xun_void_other_sky: bool

    @property
    def clamped_overcoming(self) -> bool:
        return self.earth_to_initial == self.general_to_initial == ElementRelation.REFERENCE_OVERCOMES_TARGET

    @property
    def double_ghost(self) -> bool:
        return self.initial_to_day == self.earth_to_day == ElementRelation.REFERENCE_OVERCOMES_TARGET

    @property
    def double_generation(self) -> bool:
        return self.earth_to_initial == self.general_to_initial == ElementRelation.REFERENCE_GENERATES_TARGET

    @property
    def inner_battle(self) -> bool:
        return (self.earth_to_initial == ElementRelation.REFERENCE_OVERCOMES_TARGET
                and self.general_to_initial == ElementRelation.TARGET_OVERCOMES_REFERENCE)

    @property
    def outer_battle(self) -> bool:
        return (self.general_to_initial == ElementRelation.REFERENCE_OVERCOMES_TARGET
                and self.earth_to_initial == ElementRelation.TARGET_OVERCOMES_REFERENCE)

    @property
    def xun_head_initial(self) -> bool:
        return 1 in self.xun_head_slots

    @property
    def xun_head_in_transmissions(self) -> bool:
        return bool(self.xun_head_slots)


@dataclass(frozen=True)
class CompoundChart:
    plate: Plate
    day_stem: str
    day_branch: str
    stem_branch: StemBranchFeatures
    selected: InitialFeatures | None
    conditional: tuple[InitialFeatures, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C1-R030", "DLR-C1-R035", "DLR-C1-R044",
                                 "DLR-C1-R045", "DLR-C1-R046", "DLR-C1-R065",
                                 "DLR-C2-R034")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0017", "DLR-OPEN-0021", "DLR-OPEN-0022",
                                  "DLR-OPEN-0034", "DLR-OPEN-0036", "DLR-OPEN-0040",
                                  "DLR-OPEN-0054", "DLR-OPEN-0075")


def build_compound_features(chart: ChartStructure) -> CompoundChart:
    """Source-limited conditions; unresolved transmissions stay conditional."""
    e, f = chart.day_stem, chart.day_branch
    lessons = tuple(row.lesson for row in chart.lessons)
    a, c = lessons[0].upper_branch, lessons[2].upper_branch
    dungan = build_dungan_plate(e, f, chart.plate)
    generals = build_general_plate(e, f, chart.plate)
    course = build_course_features(chart)

    def grows(x, y):
        return GENERATES[ELEMENT[x]] == ELEMENT[y]

    sb = StemBranchFeatures(
        a, c,
        grows(a, e) and grows(c, f), grows(a, f) and grows(c, e),
        overcomes(a, e) and overcomes(c, f), overcomes(a, f) and overcomes(c, e),
        grows(e, a) and grows(f, c), grows(e, c) and grows(f, a),
        grows(e, a) and grows(e, c),
        life_stage_at(ELEMENT[e], a).stage == life_stage_at(ELEMENT[f], c).stage == LifeStage.GROWTH,
        a == f, c == STEM_LODGINGS[e],
        tuple(grows(l.lower_display, l.upper_branch) for l in lessons),
        tuple(grows(l.upper_branch, l.lower_display) for l in lessons),
        tuple(overcomes(l.lower_display, l.upper_branch) for l in lessons),
        tuple(overcomes(l.upper_branch, l.lower_display) for l in lessons),
        {a, c} == {dungan.xun_head_branch, dungan.xun_tail_branch},
    )

    def initial(p):
        first = p.slots[0].position
        general = generals.for_heaven(first.branch)
        ge = GENERAL_ELEMENTS[general.general_id]
        he, ee, de = ELEMENT[first.branch], ELEMENT[first.earth_palace], ELEMENT[e]
        heads = tuple(slot.number for slot in p.slots if slot.palace_labels.xun_dun_stem == "甲")
        tails = tuple(slot.number for slot in p.slots if slot.palace_labels.xun_dun_stem == "癸")
        void_slots = tuple(slot for slot in p.slots if slot.palace_labels.is_xun_void)
        nonvoid = tuple(slot for slot in p.slots if not slot.palace_labels.is_xun_void)
        extended = (len(void_slots) == 2 and len(nonvoid) == 1
                    and generals.for_heaven(nonvoid[0].position.branch).general_id == "SKY_VOID")
        return InitialFeatures(p, general.display_name, ge,
                               element_relation(ee, he), element_relation(ge, he),
                               element_relation(he, de), element_relation(ee, de),
                               heads, tails, 1 in heads and general.general_id == "NOBLEMAN",
                               extended)

    return CompoundChart(chart.plate, e, f, sb,
                         initial(course.selected) if course.selected else None,
                         tuple(initial(p) for p in course.conditional))
