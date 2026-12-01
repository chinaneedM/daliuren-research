"""Desktop input and presentation adapters; no Tk or independent chart rules."""
from datetime import datetime
from .chart_record import ChartRecord, SelectedChartInput, build_chart_record
from .civil_record import CivilChartInput, CivilChartBatch, build_civil_charts
from .chart_time import DayBoundary
from .solar_months import MonthGeneralBoundary
from .chart_view import build_chart_view, build_civil_view


def manual_record(stem, branch, general, hour, month="", year="", natal=""):
    return build_chart_record(SelectedChartInput(
        stem, branch, general, hour, month_branch=month or None,
        current_year_branch=year or None, natal_branch=natal or None))


def civil_record(wall, zone, day_rule, general_rule, active="", fold="",
                 year="", natal=""):
    dt = datetime.fromisoformat(wall.strip())
    if dt.tzinfo is not None:
        raise ValueError("请输入不含时区偏移的本地日期时间")
    if not zone.strip():
        raise ValueError("请明确输入 IANA 时区")
    active = active.strip()
    if active.isascii() and active.isdecimal():
        active = int(active)
    return build_civil_charts(CivilChartInput(
        dt, zone.strip(), DayBoundary(day_rule), MonthGeneralBoundary(general_rule),
        active_hour=active or None if active != 0 else 0,
        fold=None if fold == "" else int(fold),
        current_year_branch=year or None, natal_branch=natal or None))


def scenario_views(record):
    if isinstance(record, ChartRecord):
        return (("手动课盘", build_chart_view(record)),)
    if isinstance(record, CivilChartBatch):
        return build_civil_view(record).scenarios
    raise TypeError("Unsupported desktop record")


def palace_text(p):
    d = p.dungan
    empty = "、".join(name for name, source in (
        ("旬空", d.xun_void_source), ("落空", d.landing_void_source))
        if source is not None) or "无两空"
    return (f"地盘 {p.earth_branch}  天盘 {p.heaven_branch}\n"
            f"{p.general.display_name}  {d.branch_relative}\n"
            f"旬遁 {d.xun_dun_stem or '无'}  五子元遁 {d.wuzi_yuandun_stem}\n"
            f"{empty}")
