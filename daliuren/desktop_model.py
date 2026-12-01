"""Desktop input and presentation adapters; no Tk or independent chart rules."""
from datetime import datetime
import re
from .year_life import YearPillar, AnnualDirection
from .seasonal_markers import Season
from .chart_record import ChartRecord, SelectedChartInput, build_chart_record
from .civil_record import CivilChartInput, CivilChartBatch, build_civil_charts
from .chart_time import DayBoundary
from .solar_months import MonthGeneralBoundary
from .case_replay import compare_records, replay_case
from .case_fixtures import frozen_cases
import json
from .chart_view import build_chart_view, build_civil_view


def _pillar(text):
    text = text.strip()
    if not text:
        return None
    if len(text) != 2:
        raise ValueError("年柱须为两个字的合法干支")
    return YearPillar(*text)


def _integer(text):
    text = text.strip()
    if not text:
        return None
    if not (text.isascii() and text.isdecimal()):
        raise ValueError("岁差须为非负整数")
    return int(text)


def year_inputs(current_year="", birth_year="", elapsed_years="",
                elapsed_mod_12="", annual_direction=""):
    return dict(current_year=_pillar(current_year), birth_year=_pillar(birth_year),
                elapsed_years=_integer(elapsed_years),
                elapsed_mod_12=_integer(elapsed_mod_12),
                annual_direction=AnnualDirection(annual_direction) if annual_direction else None)


def manual_record(stem, branch, general, hour, month="", year="", natal="",
                  *, season="", **year_fields):
    return build_chart_record(SelectedChartInput(
        stem, branch, general, hour, month_branch=month or None,
        current_year_branch=year or None, natal_branch=natal or None,
        season=Season(season) if season else None, **year_inputs(**year_fields)))


def civil_record(wall, zone, day_rule, general_rule, active="", fold="",
                 year="", natal="", *, supplied_month_branch="",
                 supplied_month_general="", table=None, **year_fields):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?", wall.strip()):
        raise ValueError("请输入完整本地日期及钟表时分，不含时区偏移")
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
        active_hour=None if active == "" else active,
        fold=None if fold == "" else int(fold),
        supplied_month_branch=supplied_month_branch or None,
        supplied_month_general=supplied_month_general or None,
        current_year_branch=year or None, natal_branch=natal or None,
        **year_inputs(**year_fields)), table=table)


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

def palace_cell_text(p):
    """Five compact lines; keep full terminology and all two-void states."""
    d = p.dungan
    empty = " ".join(name for name, source in (
        ("旬空", d.xun_void_source), ("落空", d.landing_void_source))
        if source is not None) or "无两空"
    return (f"地盘{p.earth_branch} 天盘{p.heaven_branch}\n"
            f"{p.general.display_name} {d.branch_relative}\n"
            f"旬遁{d.xun_dun_stem or '无'}\n"
            f"五子元遁{d.wuzi_yuandun_stem}\n"
            f"{empty}")

def compare_text(left, right):
    differences = compare_records(left, right)
    lines = [f"同类完整快照差异：{len(differences)} 项（非预测准确率）"]
    def value(present, v):
        return json.dumps(v, ensure_ascii=False, sort_keys=True) if present else "字段缺失"
    for diff in differences:
        lines += [diff.path, "  左：" + value(diff.left_present, diff.left),
                  "  右：" + value(diff.right_present, diff.right)]
    return "\n".join(lines)


def case_report_text(report):
    case = report.case
    lines = [case.case_id, f"来源：{case.source_id} {case.source_location}",
             "研究档案：" + case.archive_path,
             "仅对照已记录原图字段；匹配数量不裁定历史输入，也不代表预测效验。"]
    notes = {row.key: row.note for row in case.replays}
    for comp in report.comparisons:
        lines += ["", f"{comp.key} / {comp.transmission_key}",
                  notes[comp.key],
                  "三传状态：" + ("规则内已定" if comp.is_selected else "未裁或缺失"),
                  f"一致 {comp.match_count} / 不同 {comp.different_count} / 未知 {comp.unavailable_count}"]
        for row in comp.results:
            obs = row.observation
            lines.append(f"{obs.path} 原记={obs.expected!s} 复算={row.actual!s} "
                         f"{row.status.value} 来源={obs.source}")
    return "\n".join(lines)


def frozen_case_report(case_id):
    for case in frozen_cases():
        if case.case_id == case_id:
            return replay_case(case)
    raise ValueError("Unknown frozen case")
