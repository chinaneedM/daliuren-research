"""Repeatable non-gating performance baseline on the executing machine."""
from datetime import datetime
from time import perf_counter
from statistics import median
from platform import platform, python_version
import json

from daliuren import (
    SelectedChartInput, CivilChartInput, build_chart_record, build_civil_charts,
    dumps_chart, loads_chart, build_chart_view, replay_case,
)
from daliuren.foundation import BRANCHES
from daliuren.transmissions import STEMS
from daliuren.chart_time import DayBoundary
from daliuren.solar_months import MonthGeneralBoundary
from daliuren.case_fixtures import frozen_cases


def measure(label, fn, n):
    fn()  # warm-up outside timing
    times = []
    for _ in range(n):
        start = perf_counter()
        fn()
        times.append((perf_counter()-start)*1000)
    return {"operation":label,"samples":n,"median_ms":round(median(times),3),
            "max_ms":round(max(times),3)}


def main():
    inputs = tuple(SelectedChartInput(STEMS[i%10], BRANCHES[i%12],
                    BRANCHES[(i//5)%12],"子",month_branch="卯",current_year_branch="午")
                   for i in range(60))
    records = tuple(build_chart_record(x) for x in inputs)
    civil = CivilChartInput(datetime(2026,3,20,22,46),"Asia/Shanghai",
                           DayBoundary.MIDNIGHT,MonthGeneralBoundary.TERM_INSTANT_CANDIDATE)
    batch = build_civil_charts(civil)
    selected_data, batch_data = dumps_chart(records[0]), dumps_chart(batch)
    rows = [
        measure("60_selected_charts",lambda: tuple(build_chart_record(x) for x in inputs),3),
        measure("60_views",lambda: tuple(build_chart_view(r) for r in records),3),
        measure("civil_two_scenarios",lambda: build_civil_charts(civil),12),
        measure("selected_json_export",lambda: dumps_chart(records[0]),12),
        measure("selected_json_replay",lambda: loads_chart(selected_data),12),
        measure("civil_json_export",lambda: dumps_chart(batch),12),
        measure("civil_json_replay",lambda: loads_chart(batch_data),12),
        measure("five_cases",lambda: tuple(replay_case(c) for c in frozen_cases()),5),
    ]
    print("DLR_BENCHMARK " + json.dumps({"platform":platform(),"python":python_version(),
        "selected_bytes":len(selected_data.encode("utf-8")),
        "civil_bytes":len(batch_data.encode("utf-8")), "measurements":rows},sort_keys=True))


if __name__ == "__main__":
    main()
