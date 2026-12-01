"""Ordered course features, separate from transmission gates and interpretation."""
from dataclasses import dataclass
from enum import StrEnum

from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .generals import relative_to_day_stem
from .strength import ElementRelation, element_relation
from .structure import BranchPosition, ChartStructure, THREE_HARMONIES, ThreeHarmony
from .transmissions import ELEMENT, TransmissionResult, analyze_transmissions

RULESET = "R1_COURSE_STRUCTURAL_FEATURES"


class DirectLabel(StrEnum):
    SHIRU = "始入"
    CHONGSHEN = "重审"
    YUANSHOU = "元首"


@dataclass(frozen=True)
class NamedCandidate:
    name: DirectLabel
    source: str
    rule_id: str
    note: str


@dataclass(frozen=True)
class TransmissionSlot:
    number: int
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    lesson_numbers: tuple[int, ...]


@dataclass(frozen=True)
class Chain:
    order: tuple[int, int, int]
    links: tuple[ElementRelation, ElementRelation]
    last_to_day_stem: ElementRelation

    @property
    def generates(self) -> bool:
        return all(x == ElementRelation.REFERENCE_GENERATES_TARGET for x in self.links)

    @property
    def overcomes(self) -> bool:
        return all(x == ElementRelation.REFERENCE_OVERCOMES_TARGET for x in self.links)

    @property
    def generates_day_stem(self) -> bool:
        return self.generates and self.last_to_day_stem == ElementRelation.REFERENCE_GENERATES_TARGET

    @property
    def overcomes_day_stem(self) -> bool:
        return self.overcomes and self.last_to_day_stem == ElementRelation.REFERENCE_OVERCOMES_TARGET


@dataclass(frozen=True)
class OrderedFeatures:
    branches: tuple[str, str, str]
    slots: tuple[TransmissionSlot, ...]
    steps: tuple[int, int]
    all_earth: bool
    all_meng: bool
    all_yang: bool
    all_yin: bool
    harmony_membership: ThreeHarmony | None
    harmony_relative: str | None
    forward: Chain
    reverse: Chain

    @property
    def all_in_lessons(self) -> bool:
        return all(slot.lesson_numbers for slot in self.slots)

    @property
    def all_xun_void(self) -> bool:
        return all(slot.palace_labels.is_xun_void for slot in self.slots)

    @property
    def all_void_either(self) -> bool:
        return all(slot.palace_labels.void_sources for slot in self.slots)

    @property
    def void_sources(self) -> frozenset[str]:
        return frozenset().union(*(slot.palace_labels.void_sources for slot in self.slots))

    @property
    def distinct_positions(self) -> int:
        return len(set(self.branches))

    @property
    def forward_neighbors(self) -> bool:
        return self.steps == (1, 1)

    @property
    def reverse_neighbors(self) -> bool:
        return self.steps == (11, 11)


@dataclass(frozen=True)
class CourseFeatures:
    plate: Plate
    day_stem: str
    day_branch: str
    transmission_result: TransmissionResult
    direct_labels: tuple[NamedCandidate, ...]
    selected: OrderedFeatures | None
    conditional: tuple[OrderedFeatures, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C1-R016", "DLR-C1-R041", "DLR-C1-R042",
                                 "DLR-C1-R062", "DLR-C1-R064", "DLR-C2-R024",
                                 "DLR-C3-R028")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0010", "DLR-OPEN-0017", "DLR-OPEN-0018",
                                  "DLR-OPEN-0038", "DLR-OPEN-0054")


def build_course_features(chart: ChartStructure) -> CourseFeatures:
    """Project only selected or explicitly conditional transmission branches.

    Names are source-limited. Ordered structural predicates are not automatic
    historical course names; no fortune, interpretation or weighting is returned.
    """
    tr = analyze_transmissions(chart.day_stem, chart.day_branch, chart.plate)
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)
    lessons = tuple(row.lesson for row in chart.lessons)

    def relation(a, b):
        return element_relation(ELEMENT[a], ELEMENT[b])

    def chain(branches, order):
        a, b, c = (branches[i - 1] for i in order)
        return Chain(order, (relation(a, b), relation(b, c)), relation(c, chart.day_stem))

    def project(branches):
        slots = tuple(TransmissionSlot(i, position, dungan.for_heaven(position.branch),
                                       tuple(l.number for l in lessons if l.upper_branch == position.branch))
                      for i, position in enumerate(chart.project(branches), 1))
        indices = tuple(BRANCHES.index(b) for b in branches)
        group = next((g for g in THREE_HARMONIES if set(g.members) == set(branches)), None)
        return OrderedFeatures(branches, slots,
                               ((indices[1]-indices[0]) % 12, (indices[2]-indices[1]) % 12),
                               all(ELEMENT[b] == "earth" for b in branches),
                               all(b in "寅巳申亥" for b in branches),
                               all(i % 2 == 0 for i in indices),
                               all(i % 2 == 1 for i in indices), group,
                               relative_to_day_stem(chart.day_stem, group.center) if group else None,
                               chain(branches, (1,2,3)), chain(branches, (3,2,1)))

    labels = []
    # Count lesson sources, not only distinct upper branches. Restrict to
    # ordinary direct-unique gate; no labels silently propagated to special gates.
    if tr.gate == "DIRECT_UNIQUE":
        lower = sum(x.direction == "LOWER_OVERCOMES" for x in tr.overcoming)
        upper = sum(x.direction == "UPPER_OVERCOMES" for x in tr.overcoming)
        name = (DirectLabel.SHIRU if lower == 1 and upper == 0 else
                DirectLabel.CHONGSHEN if lower == 1 and upper > 0 else
                DirectLabel.YUANSHOU if lower == 0 and upper == 1 else None)
        if name is not None:
            labels.append(NamedCandidate(name, "DLR-SRC-0001 pp18-20", "DLR-C1-R016",
                                         "source-limited naming"))
        if name == DirectLabel.SHIRU:
            labels.append(NamedCandidate(DirectLabel.CHONGSHEN, "御定六壬直指 digital text",
                                         "DLR-C1-R016", "SESSION-0024; edition not adjudicated"))
    return CourseFeatures(chart.plate, chart.day_stem, chart.day_branch, tr, tuple(labels),
                          project(tr.selected) if tr.selected else None,
                          tuple(project(t) for t in tr.conditional_projections))
