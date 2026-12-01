"""Month branch and month general from a versioned sequence of solar terms."""

import csv
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta, tzinfo
from enum import StrEnum
from functools import cache
from importlib.resources import files

from .chart_time import ChartTime

RULESET = "JINZHEN_R1_SOLAR_MONTHS"
NAOJ_SOURCE = "NAOJ_ECO_REKIYOU_2024_2027_JST_MINUTE_R1"
MONTH_BRANCHES = dict(zip(range(15, 360, 30), "辰巳午未申酉戌亥子丑寅卯"))
MONTH_GENERALS = dict(zip(range(0, 360, 30), "戌酉申未午巳辰卯寅丑子亥"))
TERM_NAMES = (
    "春分", "清明", "谷雨", "立夏", "小满", "芒种", "夏至", "小暑",
    "大暑", "立秋", "处暑", "白露", "秋分", "寒露", "霜降", "立冬",
    "小雪", "大雪", "冬至", "小寒", "大寒", "立春", "雨水", "惊蛰",
)


class MonthGeneralBoundary(StrEnum):
    JINZHEN_LOCAL_CIVIL_DAY = "JINZHEN_LOCAL_CIVIL_DAY"
    TERM_INSTANT_CANDIDATE = "TERM_INSTANT_CANDIDATE"


@dataclass(frozen=True)
class SolarTerm:
    longitude: int
    utc_time: datetime

    def __post_init__(self) -> None:
        if type(self.longitude) is not int or self.longitude not in range(0, 360, 15):
            raise ValueError("Solar-term longitude must be a 15-degree step in [0, 360)")
        if not isinstance(self.utc_time, datetime) or self.utc_time.utcoffset() != timedelta(0):
            raise ValueError("Solar terms require an explicit UTC time")
        object.__setattr__(self, "utc_time", self.utc_time.astimezone(UTC))

    @property
    def name(self) -> str:
        return TERM_NAMES[self.longitude // 15]


@dataclass(frozen=True)
class SolarTermTable:
    source: str
    time_tolerance: timedelta
    terms: tuple[SolarTerm, ...]

    def __post_init__(self) -> None:
        terms = tuple(self.terms)
        if not self.source.strip() or len(terms) < 4:
            raise ValueError("A solar-term table needs a source and at least four consecutive terms")
        if not timedelta(0) <= self.time_tolerance < timedelta(days=1):
            raise ValueError("Expected a nonnegative time tolerance shorter than one day")
        for previous, current in zip(terms, terms[1:]):
            if current.longitude != (previous.longitude + 15) % 360:
                raise ValueError("Solar-term table has a skipped or duplicated longitude")
            if not timedelta(days=10) < current.utc_time - previous.utc_time < timedelta(days=20):
                raise ValueError("Solar-term table has an inconsistent time sequence")
        object.__setattr__(self, "terms", terms)


@dataclass(frozen=True)
class TermBranch:
    branch: str
    term: SolarTerm


@dataclass(frozen=True)
class BranchChoice:
    candidates: tuple[TermBranch, ...]

    @property
    def branch(self) -> str | None:
        return self.candidates[0].branch if len(self.candidates) == 1 else None


@dataclass(frozen=True)
class SolarMonths:
    month_branch: BranchChoice
    month_general: BranchChoice
    month_general_boundary: MonthGeneralBoundary
    calendar_timezone_key: str
    term_source: str
    time_tolerance: timedelta
    ruleset: str = RULESET


@cache
def bundled_solar_terms() -> SolarTermTable:
    """Read the attributed NAOJ minute values normalized to UTC."""
    path = files(__package__).joinpath("data", "naoj_solar_terms_2024_2027.csv")
    with path.open(encoding="utf-8", newline="") as stream:
        terms = tuple(
            SolarTerm(int(row["longitude"]), datetime.fromisoformat(row["utc_time"]))
            for row in csv.DictReader(stream)
        )
    # The publisher gives minute values. The working envelope also covers
    # differences between rounding and truncation to a minute.
    return SolarTermTable(NAOJ_SOURCE, timedelta(minutes=1), terms)


def _choose_branch(at: datetime, table: SolarTermTable, branches: dict[int, str],
                   civil_zone: tzinfo | None = None) -> BranchChoice:
    at_key = at.astimezone(civil_zone).date() if civil_zone is not None else at
    previous = None
    for term in table.terms:
        if term.longitude not in branches:
            continue
        current = TermBranch(branches[term.longitude], term)
        first = term.utc_time - table.time_tolerance
        last = term.utc_time + table.time_tolerance
        if civil_zone is not None:
            first, last = sorted((first.astimezone(civil_zone).date(),
                                  last.astimezone(civil_zone).date()))
        if at_key < last:
            if previous is None:
                break
            if at_key < first:
                return BranchChoice((previous,))
            return BranchChoice((previous, current))
        previous = current
    raise ValueError(f"Chart time lacks bracketing solar terms in {table.source}")


def resolve_solar_months(
    chart_time: ChartTime, *,
    month_general_boundary: MonthGeneralBoundary = MonthGeneralBoundary.JINZHEN_LOCAL_CIVIL_DAY,
    table: SolarTermTable | None = None,
) -> SolarMonths:
    """Use the real chart time and retain both choices in an uncertain transition."""
    boundary = MonthGeneralBoundary(month_general_boundary)
    if table is None:
        table = bundled_solar_terms()
    zone = None
    if boundary == MonthGeneralBoundary.JINZHEN_LOCAL_CIVIL_DAY:
        zone = chart_time.local_time.tzinfo
    return SolarMonths(
        month_branch=_choose_branch(chart_time.utc_time, table, MONTH_BRANCHES),
        month_general=_choose_branch(chart_time.utc_time, table, MONTH_GENERALS, zone),
        month_general_boundary=boundary,
        calendar_timezone_key=chart_time.timezone_key,
        term_source=table.source,
        time_tolerance=table.time_tolerance,
    )
