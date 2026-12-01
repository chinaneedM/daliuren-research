"""Month-based 生气/死气, distinct from lifecycle phases and generating relations."""

from dataclasses import dataclass
from enum import StrEnum

from .calendar_markers import CalendarScenario, CalendarSource
from .dungan import DunganPalaceLabel, build_dungan_plate
from .foundation import BRANCHES, Plate
from .structure import BranchPosition, ChartStructure
from .transmissions import ELEMENT, overcomes, shift

RULESET = "R1_MONTH_QI_ZI_START_OPPOSITION"
RULE_WITNESSES = ("DLR-WIT-0500", "DLR-WIT-0430")
VARIANT_WITNESS = "DLR-WIT-0429"


class MonthQiKind(StrEnum):
    LIFE_QI = "生气"
    DEATH_QI = "死气"


class QiRelation(StrEnum):
    LIFE_OVERCOMES_DEATH = "生气克死气"
    DEATH_OVERCOMES_LIFE = "死气克生气"
    SAME_ELEMENT = "同五行比和"


@dataclass(frozen=True)
class MonthQiMarker:
    kind: MonthQiKind
    month_branch: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    source: CalendarSource = CalendarSource.MONTH_BRANCH
    ruleset: str = RULESET


@dataclass(frozen=True)
class RecordedVariant:
    """An isolated reading, not an implemented complete alternate month table."""
    kind: MonthQiKind
    month_branch: str
    position: BranchPosition
    palace_labels: DunganPalaceLabel
    witness_id: str
    status: str = "UNRESOLVED_DIGITAL_TRANSCRIPTION"


@dataclass(frozen=True)
class MonthQi:
    plate: Plate
    month_branch: str | None
    life_qi: MonthQiMarker | None
    death_qi: MonthQiMarker | None
    relation: QiRelation | None
    recorded_variants: tuple[RecordedVariant, ...]
    ruleset: str = RULESET
    rule_ids: tuple[str, ...] = ("DLR-C2-R012", "DLR-C2-R017")
    witness_ids: tuple[str, ...] = RULE_WITNESSES
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0050", "DLR-OPEN-0097", "DLR-OPEN-0100", "DLR-OPEN-0101")

    @property
    def markers(self) -> tuple[MonthQiMarker, ...]:
        return tuple(item for item in (self.life_qi, self.death_qi) if item is not None)

    def for_heaven(self, branch: str) -> tuple[MonthQiMarker, ...]:
        if branch not in BRANCHES:
            raise ValueError("Expected an earthly branch")
        return tuple(item for item in self.markers if item.position.branch == branch)

    def project(self, branches: tuple[str, ...]) -> tuple[tuple[MonthQiMarker, ...], ...]:
        return tuple(self.for_heaven(branch) for branch in branches)


def build_month_qi(chart: ChartStructure, *, month_branch: str | None = None) -> MonthQi:
    """Compute the named rule only from an explicitly selected month branch.

    The p246 and p259 research records do not establish the reading for every
    historical school. In particular, the eighth-month transcription variant
    is separately located but does not alter the named opposition rule.
    """
    if month_branch is None:
        return MonthQi(chart.plate, None, None, None, None, ())
    if month_branch not in BRANCHES:
        raise ValueError("Expected a selected month branch")
    dungan = build_dungan_plate(chart.day_stem, chart.day_branch, chart.plate)
    life, death = shift(month_branch, -2), shift(month_branch, 4)

    def marker(kind, branch):
        return MonthQiMarker(kind, month_branch, chart.project((branch,))[0],
                             dungan.for_heaven(branch))

    if ELEMENT[life] == ELEMENT[death]:
        relation = QiRelation.SAME_ELEMENT
    elif overcomes(life, death):
        relation = QiRelation.LIFE_OVERCOMES_DEATH
    elif overcomes(death, life):
        relation = QiRelation.DEATH_OVERCOMES_LIFE
    else:
        raise AssertionError("Opposed branches should overcome or share an element")

    variants = ()
    if month_branch == "酉":
        variants = (RecordedVariant(
            MonthQiKind.LIFE_QI, month_branch, chart.project(("午",))[0],
            dungan.for_heaven("午"), VARIANT_WITNESS),)
    return MonthQi(chart.plate, month_branch, marker(MonthQiKind.LIFE_QI, life),
                   marker(MonthQiKind.DEATH_QI, death), relation, variants)


def month_qi_for_scenario(scenario: CalendarScenario) -> MonthQi:
    """Keep each solar-calendar scenario separate, using its selected month."""
    if (scenario.markers.plate != scenario.chart.plate
            or scenario.markers.month_branch != scenario.month_term.branch
            or scenario.chart.plate.month_general != scenario.general_term.branch):
        raise ValueError("Inconsistent calendar scenario")
    return build_month_qi(scenario.chart, month_branch=scenario.month_term.branch)
