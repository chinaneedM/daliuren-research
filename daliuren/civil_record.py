"""Civil-time entry point for source-bound unified chart candidates."""
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json

from .chart_time import ChartTime, DayBoundary, resolve_chart_time
from .solar_months import (
    MonthGeneralBoundary, SolarMonths, SolarTermTable, TermBranch,
    bundled_solar_terms, resolve_solar_months,
)
from .calendar_markers import calendar_marker_scenarios
from .chart_record import ChartRecord, SelectedChartInput, build_chart_record
from .year_life import AnnualDirection, YearPillar

SCHEMA = "DLR_CIVIL_CHART_BATCH_R1"


@dataclass(frozen=True)
class CivilChartInput:
    wall_time: datetime
    timezone_key: str
    day_boundary: DayBoundary
    month_general_boundary: MonthGeneralBoundary = MonthGeneralBoundary.JINZHEN_LOCAL_CIVIL_DAY
    active_hour: str | int | None = None
    fold: int | None = None
    supplied_month_branch: str | None = None
    supplied_month_general: str | None = None
    current_year_branch: str | None = None
    current_year: YearPillar | None = None
    birth_year: YearPillar | None = None
    natal_branch: str | None = None
    elapsed_years: int | None = None
    elapsed_mod_12: int | None = None
    annual_direction: AnnualDirection | None = None


def term_table_fingerprint(table: SolarTermTable) -> str:
    """Content identity, not a claim about the historical authority of a table."""
    data = {
        "source": table.source,
        "tolerance_us": (
            (table.time_tolerance.days * 86400 + table.time_tolerance.seconds) * 1000000
            + table.time_tolerance.microseconds
        ),
        "terms": [[term.longitude, term.utc_time.isoformat()] for term in table.terms],
    }
    return sha256(json.dumps(data, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class CivilChartScenario:
    key: str
    month_term: TermBranch
    general_term: TermBranch
    chart: ChartRecord


@dataclass(frozen=True)
class CivilChartBatch:
    inputs: CivilChartInput
    clock: ChartTime
    solar_months: SolarMonths
    table: SolarTermTable
    table_fingerprint: str
    scenarios: tuple[CivilChartScenario, ...]
    schema: str = SCHEMA

    @property
    def selected(self) -> CivilChartScenario | None:
        """Unique within explicit policies/filters only; never select first of many."""
        return self.scenarios[0] if len(self.scenarios) == 1 else None

    @property
    def is_ambiguous(self) -> bool:
        return len(self.scenarios) > 1

    def scenario(self, key: str) -> CivilChartScenario:
        for row in self.scenarios:
            if row.key == key:
                return row
        raise KeyError(key)


def build_civil_charts(inputs: CivilChartInput, *,
                       table: SolarTermTable | None = None) -> CivilChartBatch:
    """Resolve actual clock time independently of the selected divination hour.

    A repeated local time requires explicit fold, and a nonexistent time
    raises. Solar-term ambiguity remains a batch of independent charts.
    Compatible supplied month/general filters are explicit selections;
    original unfiltered calendar evidence remains in solar_months.
    Year boundaries are not inferred from civil date, month branch or natal data.
    """
    clock = resolve_chart_time(inputs.wall_time, inputs.timezone_key, inputs.day_boundary,
                               active_hour=inputs.active_hour, fold=inputs.fold)
    table = bundled_solar_terms() if table is None else table
    solar = resolve_solar_months(clock, month_general_boundary=inputs.month_general_boundary,
                                 table=table)
    year = inputs.current_year.branch if inputs.current_year is not None else inputs.current_year_branch
    pairs = calendar_marker_scenarios(
        clock.day_stem, clock.day_branch, clock.selected_hour_branch, solar,
        current_year_branch=year, supplied_month_branch=inputs.supplied_month_branch,
        supplied_month_general=inputs.supplied_month_general,
    )
    scenarios = []
    for pair in pairs:
        chosen = SelectedChartInput(
            clock.day_stem, clock.day_branch, pair.general_term.branch,
            clock.selected_hour_branch, month_branch=pair.month_term.branch,
            current_year_branch=inputs.current_year_branch, current_year=inputs.current_year,
            birth_year=inputs.birth_year, natal_branch=inputs.natal_branch,
            elapsed_years=inputs.elapsed_years, elapsed_mod_12=inputs.elapsed_mod_12,
            annual_direction=inputs.annual_direction,
        )
        record = build_chart_record(chosen)
        if record.structure != pair.chart or record.calendar != pair.markers:
            raise ValueError("Inconsistent calendar scenario and unified chart")
        key = "month:" + pair.month_term.branch + "/general:" + pair.general_term.branch
        scenarios.append(CivilChartScenario(key, pair.month_term, pair.general_term, record))
    return CivilChartBatch(inputs, clock, solar, table, term_table_fingerprint(table), tuple(scenarios))
