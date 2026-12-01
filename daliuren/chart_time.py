"""Resolve civil time and a selected hour under explicit charting conventions."""

from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from enum import StrEnum
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from .foundation import BRANCHES
from .transmissions import STEMS

RULESET = "R1_PROLEPTIC_GREGORIAN_IANA_CIVIL"
JIAZI_ANCHOR = date(2024, 1, 1)


class DayBoundary(StrEnum):
    MIDNIGHT = "MIDNIGHT"
    ZI_START_23 = "ZI_START_23"


class HourSource(StrEnum):
    CLOCK = "CLOCK"
    ACTIVE_BRANCH = "ACTIVE_BRANCH"
    ACTIVE_NUMBER = "ACTIVE_NUMBER"


@dataclass(frozen=True)
class ChartTime:
    local_time: datetime
    utc_time: datetime
    timezone_key: str
    day_boundary: DayBoundary
    pillar_date: date
    day_stem: str
    day_branch: str
    clock_hour_branch: str
    selected_hour_branch: str
    hour_source: HourSource
    active_number: int | None
    ruleset: str = RULESET


def sexagenary_day(civil_date: date) -> tuple[str, str]:
    """Use the Gregorian date label and the PMO almanac's 2024-01-01 甲子."""
    if not isinstance(civil_date, date) or isinstance(civil_date, datetime):
        raise ValueError("Expected a Gregorian date without a time")
    cycle_day = (civil_date - JIAZI_ANCHOR).days % 60
    return STEMS[cycle_day % 10], BRANCHES[cycle_day % 12]


def _resolve_local_time(wall_time: datetime, zone: ZoneInfo, fold: int | None) -> datetime:
    """Check whether the local clock reading has zero, one, or two UTC instants."""
    possibilities = []
    for choice in (0, 1):
        local = wall_time.replace(tzinfo=zone, fold=choice)
        round_trip = local.astimezone(UTC).astimezone(zone)
        if round_trip.replace(tzinfo=None) == wall_time and round_trip.fold == choice:
            possibilities.append(local)
    if not possibilities:
        raise ValueError("Local time falls in a time-zone gap")
    if fold is None:
        if len(possibilities) == 2:
            raise ValueError("Ambiguous local time requires fold=0 or fold=1")
        return possibilities[0]
    for local in possibilities:
        if local.fold == fold:
            return local
    raise ValueError("The requested fold does not exist at this local time")


def resolve_chart_time(wall_time: datetime, timezone_key: str, day_boundary: DayBoundary,
                       *, active_hour: str | int | None = None,
                       fold: int | None = None) -> ChartTime:
    """Use an IANA civil clock and an explicit day-boundary convention.

    An active hour is a selected branch or a recorded number from 1 through 12.
    It affects the selected branch only. Pass fold explicitly for a repeated clock reading.
    """
    if not isinstance(wall_time, datetime) or wall_time.tzinfo is not None or wall_time.fold:
        raise ValueError("Supply a plain local clock reading, with time zone and fold separately")
    if fold is not None and (type(fold) is not int or fold not in (0, 1)):
        raise ValueError("Expected fold=0 or fold=1")
    boundary = DayBoundary(day_boundary)
    try:
        zone = ZoneInfo(timezone_key)
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"Unknown IANA time zone: {timezone_key!r}") from exc
    local_time = _resolve_local_time(wall_time, zone, fold)
    pillar_date = local_time.date()
    if boundary == DayBoundary.ZI_START_23 and local_time.hour == 23:
        pillar_date += timedelta(days=1)
    day_stem, day_branch = sexagenary_day(pillar_date)

    clock_branch = BRANCHES[((local_time.hour + 1) // 2) % 12]
    active_number = None
    if active_hour is None:
        selected_branch, source = clock_branch, HourSource.CLOCK
    elif isinstance(active_hour, str) and active_hour in BRANCHES:
        selected_branch, source = active_hour, HourSource.ACTIVE_BRANCH
    elif type(active_hour) is int and 1 <= active_hour <= 12:
        selected_branch, source = BRANCHES[active_hour - 1], HourSource.ACTIVE_NUMBER
        active_number = active_hour
    else:
        raise ValueError("Active hour must be an earthly branch or an integer from 1 to 12")

    return ChartTime(
        local_time=local_time,
        utc_time=local_time.astimezone(UTC),
        timezone_key=timezone_key,
        day_boundary=boundary,
        pillar_date=pillar_date,
        day_stem=day_stem,
        day_branch=day_branch,
        clock_hour_branch=clock_branch,
        selected_hour_branch=selected_branch,
        hour_source=source,
        active_number=active_number,
    )
