"""Unified selected-input chart record, retaining source-bounded alternatives."""
from dataclasses import dataclass
from enum import StrEnum

from .foundation import BRANCHES, Plate, Lesson, make_plate
from .structure import BranchPosition, ChartStructure, build_chart_structure
from .generals import GeneralPlate, PalaceLabel, build_general_plate
from .dungan import DunganPlate, DunganPalaceLabel, build_dungan_plate
from .lifecycle import LifeCycleChart, LifeCyclePosition, build_lifecycle
from .year_life import AnnualDirection, YearPillar, YearLife, resolve_year_life
from .shensha import ShenshaChart, build_shensha
from .calendar_markers import CalendarMarkers, build_calendar_markers
from .month_qi import MonthQi, build_month_qi
from .horses import HorseChart, build_horses
from .du_markers import DuChart, build_du_markers
from .seasonal_markers import Season, SeasonalChart, build_seasonal_markers
from .pardon_markers import PardonChart, build_pardon_markers
from .binding_markers import BindingChart, build_binding_markers
from .annual_markers import AnnualChart, build_annual_markers
from .strength import StrengthChart, StrengthPosition, build_strength
from .course_features import CourseFeatures, build_course_features
from .compound_features import CompoundChart, build_compound_features

SCHEMA = "DLR_SELECTED_CHART_R1"


@dataclass(frozen=True)
class SelectedChartInput:
    day_stem: str
    day_branch: str
    month_general: str
    chosen_hour: str
    month_branch: str | None = None
    season: Season | None = None
    current_year_branch: str | None = None
    current_year: YearPillar | None = None
    birth_year: YearPillar | None = None
    natal_branch: str | None = None
    elapsed_years: int | None = None
    elapsed_mod_12: int | None = None
    annual_direction: AnnualDirection | None = None


class MarkerStatus(StrEnum):
    KNOWN = "KNOWN"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class MarkerRecord:
    key: str
    name: str
    position: BranchPosition | None
    source_paths: tuple[str, ...]
    aliases: tuple[str, ...] = ()
    choice_group: str | None = None

    @property
    def status(self) -> MarkerStatus:
        return MarkerStatus.KNOWN if self.position is not None else MarkerStatus.UNKNOWN


@dataclass(frozen=True)
class MarkerOption:
    key: str
    marker_keys: tuple[str, ...]
    note: str


@dataclass(frozen=True)
class MarkerChoice:
    key: str
    options: tuple[MarkerOption, ...]
    selected: None = None  # Neither historical precedence nor user choice inferred.


@dataclass(frozen=True)
class PalaceRecord:
    earth_branch: str
    heaven_branch: str
    general: PalaceLabel
    dungan: DunganPalaceLabel
    lifecycle: LifeCyclePosition
    strength: StrengthPosition
    common_marker_keys: tuple[str, ...]
    candidate_marker_keys: tuple[str, ...]
    lesson_slots: tuple[int, ...]

    @property
    def palace_id(self) -> str:
        return self.earth_branch


@dataclass(frozen=True)
class LessonRef:
    lesson: Lesson
    palace_id: str


@dataclass(frozen=True)
class TransmissionRef:
    number: int
    heaven_branch: str
    palace_id: str


@dataclass(frozen=True)
class RuleTrace:
    component: str
    ruleset: str
    rule_ids: tuple[str, ...]
    issue_ids: tuple[str, ...]


@dataclass(frozen=True)
class ChartRecord:
    inputs: SelectedChartInput
    plate: Plate
    explicit_calendar_year_branch: str | None
    structure: ChartStructure
    generals: GeneralPlate
    dungan: DunganPlate
    lifecycle: LifeCycleChart
    year_life: YearLife
    day_markers: ShenshaChart
    calendar: CalendarMarkers
    month_qi: MonthQi
    horses: HorseChart
    du: DuChart
    seasonal: SeasonalChart
    pardons: PardonChart
    bindings: BindingChart
    annual: AnnualChart
    strength: StrengthChart
    course: CourseFeatures
    compound: CompoundChart
    palaces: tuple[PalaceRecord, ...]
    lessons: tuple[LessonRef, ...]
    selected_transmissions: tuple[TransmissionRef, ...] | None
    conditional_transmissions: tuple[tuple[TransmissionRef, ...], ...]
    markers: tuple[MarkerRecord, ...]
    marker_choices: tuple[MarkerChoice, ...]
    rule_traces: tuple[RuleTrace, ...]
    schema: str = SCHEMA

    def on_earth(self, branch: str) -> PalaceRecord:
        return self.palaces[BRANCHES.index(branch)]

    def for_heaven(self, branch: str) -> PalaceRecord:
        return self.on_earth(self.plate.earth_under(branch))

    def marker(self, key: str) -> MarkerRecord:
        for row in self.markers:
            if row.key == key:
                return row
        raise KeyError(key)

    @property
    def unknown_marker_keys(self) -> tuple[str, ...]:
        return tuple(row.key for row in self.markers if row.position is None)

    @property
    def issue_ids(self) -> tuple[str, ...]:
        return tuple(dict.fromkeys(i for trace in self.rule_traces for i in trace.issue_ids))


def build_chart_record(inputs: SelectedChartInput) -> ChartRecord:
    """Build a record for one explicit plate, without calendar guessing.

    Module-specific source results are retained. The canonical palace view
    stores references to one marker index, and never flattens rival tables.
    Year-life inferences are not promoted to explicit calendar year inputs.
    """
    e, f = inputs.day_stem, inputs.day_branch
    plate = make_plate(inputs.month_general, inputs.chosen_hour)
    chart = build_chart_structure(e, f, plate)
    yl = resolve_year_life(
        chart, birth_year=inputs.birth_year, natal_branch=inputs.natal_branch,
        current_year=inputs.current_year, current_year_branch=inputs.current_year_branch,
        elapsed_years=inputs.elapsed_years, elapsed_mod_12=inputs.elapsed_mod_12,
        direction=inputs.annual_direction,
    )
    y = inputs.current_year.branch if inputs.current_year is not None else inputs.current_year_branch
    m, season = inputs.month_branch, inputs.season
    gp = build_general_plate(e, f, plate)
    dp = build_dungan_plate(e, f, plate)
    life = build_lifecycle(chart)
    sh = build_shensha(chart)
    cal = build_calendar_markers(chart, current_year_branch=y, month_branch=m)
    qi = build_month_qi(chart, month_branch=m)
    horses = build_horses(chart, current_year_branch=y, month_branch=m)
    du = build_du_markers(chart)
    seasonal = build_seasonal_markers(chart, month_branch=m, season=season)
    pardons = build_pardon_markers(chart, month_branch=m, season=season)
    bindings = build_binding_markers(chart, month_branch=m, season=season)
    annual = build_annual_markers(chart, current_year_branch=y)
    strength = build_strength(chart, month_branch=m, season=season)
    course = build_course_features(chart)
    compound = build_compound_features(chart)

    markers = []

    def add(key, name, marker, paths, aliases=(), choice=None, equivalent=()):
        position = None if marker is None else marker.position
        # Fail on divergent duplicates rather than pick a convenient copy.
        for other in equivalent:
            if (other is None) != (marker is None):
                raise ValueError("Shared marker missing in only one module: " + key)
            if other is not None and (other.position != position or other.palace_labels != marker.palace_labels):
                raise ValueError("Conflicting shared marker: " + key)
        if marker is not None and (position != chart.project((position.branch,))[0]
                                   or marker.palace_labels != dp.for_heaven(position.branch)):
            raise ValueError("Inconsistent palace marker: " + key)
        markers.append(MarkerRecord(key, name, position, paths, aliases, choice))

    add("day.virtue", "日德", sh.day_virtue, ("day_markers.day_virtue",), ("干德",))
    add("horse.day", "日支驿马", sh.day_horse, ("day_markers.day_horse", "horses.day_horse"),
        equivalent=(horses.day_horse,))
    add("xun.ding", "旬丁", sh.xun_ding, ("day_markers.xun_ding",))
    add("xun.head", "旬首", sh.xun_head, ("day_markers.xun_head",), ("仪神",))
    add("xun.tail", "旬尾", sh.xun_tail, ("day_markers.xun_tail",), ("闭口（旬尾称名）",))
    add("calendar.year", "太岁", cal.year, ("calendar.year", "annual.year"), equivalent=(annual.year,))
    add("calendar.year_break", "岁破", cal.year_break, ("calendar.year_break", "annual.year_break"),
        ("大耗",), equivalent=(annual.year_break,))
    add("calendar.month", "月建", cal.month, ("calendar.month",))
    add("calendar.general", "月将", cal.month_general, ("calendar.month_general",), ("太阳",))
    add("month_break.opposition", "月破（冲月建）", cal.month_break_opposition,
        ("calendar.month_break_opposition",), choice="month_break")
    # 绞神 is a known binding marker regardless of the historical name 月破.
    add("binding.twist", "绞神", bindings.twist, ("bindings.twist", "calendar.month_break_jinzhen_p246"),
        ("月破（金针p246称法候选）",), equivalent=(cal.month_break_jinzhen_p246,))
    for key, name, item in (("life", "生气", qi.life_qi), ("death", "死气", qi.death_qi)):
        add("month_qi."+key, name, item, ("month_qi."+key+"_qi",))
    for key, name, item, path in (
        ("year", "年支驿马", horses.year_horse, "year_horse"),
        ("month", "月支驿马", horses.month_horse, "month_horse"),
        ("tianma", "天马", horses.tianma, "tianma"),
    ):
        add("horse."+key, name, item, ("horses."+path,))
    for key, name, item, path in (
        ("hanging", "悬索", bindings.hanging_cord, "hanging_cord"),
        ("long", "长绳", bindings.long_cord, "long_cord"),
        ("silk", "丝麻", bindings.silk, "silk"),
        ("hook", "勾神", bindings.hook, "hook"),
    ):
        add("binding."+key, name, item, ("bindings."+path,))
    add("season.virtue", "月德", seasonal.month_virtue, ("seasonal.month_virtue",))
    add("season.joy", "天喜", seasonal.heaven_joy, ("seasonal.heaven_joy",))
    add("season.travel_guide", "游神", seasonal.travel_guide, ("seasonal.travel_guide",), choice="travel")
    add("season.travel_daquan", "游神", seasonal.travel_daquan, ("seasonal.travel_daquan",), choice="travel")
    add("pardon.season", "天赦", pardons.seasonal_pardon, ("pardons.seasonal_pardon",))
    add("grace.jinzhen", "皇恩大赦", pardons.jinzhen_grace, ("pardons.jinzhen_grace",), choice="grace")
    add("grace.cunyan", "皇恩", pardons.cunyan_grace, ("pardons.cunyan_grace",), choice="grace")
    for key, variant in (("primary", du.primary), ("alternative", du.alternative)):
        for subkey, name in (("youdu", "游都"), ("ludu", "鲁都")):
            add("du."+key+"."+subkey, name, getattr(variant, subkey),
                ("du."+key+"."+subkey,), choice="du")
    add("annual.old_year", "病符", annual.old_year, ("annual.old_year",))
    for key, source in (("primary", annual), ("reversed", annual.direction_candidate)):
        prefix = "annual." if key == "primary" else "annual.direction_candidate."
        for subkey, name in (("mourning_gate", "丧门"), ("condolence", "吊客")):
            add("annual."+key+"."+subkey, name,
                getattr(source, subkey) if source is not None else None,
                (prefix+subkey,), choice="annual_direction")

    choices = (
        MarkerChoice("month_break", (
            MarkerOption("opposition", ("month_break.opposition",), "冲月建"),
            MarkerOption("jinzhen_p246", ("binding.twist",), "同一绞神位置的称法候选"),
        )),
        MarkerChoice("travel", (
            MarkerOption("guide", ("season.travel_guide",), "指南、金针口径"),
            MarkerOption("daquan", ("season.travel_daquan",), "大全口径"),
        )),
        MarkerChoice("grace", (
            MarkerOption("jinzhen", ("grace.jinzhen",), "金针月表"),
            MarkerOption("cunyan", ("grace.cunyan",), "存验月表"),
        )),
        MarkerChoice("du", (
            MarkerOption("primary", ("du.primary.youdu", "du.primary.ludu"), "完整参考表"),
            MarkerOption("alternative", ("du.alternative.youdu", "du.alternative.ludu"), "翠雨歌数字录文，乙日未知"),
        )),
        MarkerChoice("annual_direction", (
            MarkerOption("primary", ("annual.primary.mourning_gate", "annual.primary.condolence"), "大全口径"),
            MarkerOption("reversed", ("annual.reversed.mourning_gate", "annual.reversed.condolence"),
                         "金针课例反向敏感性假设，未裁"),
        )),
    )
    lesson_refs = tuple(LessonRef(row.lesson, row.lesson.source_earth_branch) for row in chart.lessons)
    palaces = tuple(PalaceRecord(
        earth, heaven, gp.on_earth(earth), dp.on_earth(earth),
        life.for_heaven(heaven), strength.for_heaven(heaven),
        tuple(row.key for row in markers if row.position is not None
              and row.position.earth_palace == earth and row.choice_group is None),
        tuple(row.key for row in markers if row.position is not None
              and row.position.earth_palace == earth and row.choice_group is not None),
        tuple(ref.lesson.number for ref in lesson_refs if ref.palace_id == earth),
    ) for earth, heaven in plate.pairs())

    def refs(ordered):
        return tuple(TransmissionRef(slot.number, slot.position.branch, slot.position.earth_palace)
                     for slot in ordered.slots)

    components = (
        ("structure", chart), ("generals", gp), ("dungan", dp), ("lifecycle", life),
        ("year_life", yl), ("day_markers", sh), ("calendar", cal), ("month_qi", qi),
        ("horses", horses), ("du", du), ("seasonal", seasonal), ("pardons", pardons),
        ("bindings", bindings), ("annual", annual), ("strength", strength),
        ("transmissions", course.transmission_result), ("course", course), ("compound", compound),
    )
    traces = (RuleTrace("foundation", "JINZHEN_FIXED_PLATE_R1",
                        ("DLR-C1-R012", "DLR-C1-R013"), ()),) + tuple(
        RuleTrace(name, result.ruleset, result.rule_ids, result.issue_ids)
        for name, result in components
    )
    return ChartRecord(inputs, plate, y, chart, gp, dp, life, yl, sh, cal, qi, horses, du,
                       seasonal, pardons, bindings, annual, strength, course, compound,
                       palaces, lesson_refs, refs(course.selected) if course.selected else None,
                       tuple(refs(row) for row in course.conditional), tuple(markers), choices, traces)
