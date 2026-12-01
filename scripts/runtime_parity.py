"""Compare exact serialized deterministic output across two runtimes."""
import argparse
from datetime import datetime
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from daliuren import SelectedChartInput, CivilChartInput, build_chart_record, build_civil_charts
from daliuren.chart_file import dumps_chart, load_chart, save_chart, _snapshot, _canonical
from daliuren.case_fixtures import frozen_cases
from daliuren.case_replay import replay_case
from daliuren.chart_time import DayBoundary
from daliuren.solar_months import MonthGeneralBoundary
from daliuren.foundation import BRANCHES
from daliuren.transmissions import STEMS


def fingerprint(value):
    return sha256(value).hexdigest()


def generate(directory):
    directory.mkdir(parents=True, exist_ok=False)
    records = {}
    for i, offset in product(range(60), range(12)):
        chart = build_chart_record(SelectedChartInput(STEMS[i%10], BRANCHES[i%12],
                                                        BRANCHES[offset], "子"))
        records[f"manual/{i:02d}/{offset:02d}"] = fingerprint(dumps_chart(chart).encode("utf-8"))
    scenarios = (
        ("p34", build_chart_record(SelectedChartInput("丁","亥","戌","巳"))),
        ("conditional", build_chart_record(SelectedChartInput("戊","辰","午","子"))),
        ("civil_boundary", build_civil_charts(CivilChartInput(datetime(2026,3,20,22,46),
             "Asia/Shanghai", DayBoundary.MIDNIGHT, MonthGeneralBoundary.TERM_INSTANT_CANDIDATE))),
        ("civil_late_zi", build_civil_charts(CivilChartInput(datetime(2026,3,20,23,30),
             "Asia/Shanghai", DayBoundary.ZI_START_23, active_hour=12))),
        ("civil_fold0", build_civil_charts(CivilChartInput(datetime(2025,11,2,1,30),
             "America/New_York", DayBoundary.MIDNIGHT, fold=0))),
        ("civil_fold1", build_civil_charts(CivilChartInput(datetime(2025,11,2,1,30),
             "America/New_York", DayBoundary.MIDNIGHT, fold=1))),
    )
    for key, record in scenarios:
        save_chart(directory / (key+".json"), record)
        records["file/"+key] = fingerprint(dumps_chart(record).encode("utf-8"))
    for case in frozen_cases():
        records["case/"+case.case_id] = fingerprint(_canonical(_snapshot(replay_case(case))))
    (directory / "manifest.json").write_text(json.dumps(records,sort_keys=True,indent=2)+"\n",
                                             encoding="utf-8")
    print("DLR_RUNTIME_FINGERPRINTS", len(records))


def compare(left, right):
    a = json.loads((left / "manifest.json").read_text(encoding="utf-8"))
    b = json.loads((right / "manifest.json").read_text(encoding="utf-8"))
    differences = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
    if differences:
        raise ValueError("Runtime fingerprint differences: " + repr(differences))
    if len(a) != 731:
        raise ValueError("Unexpected fingerprint count")
    for folder in (left, right):
        for path in sorted(folder.glob("*.json")):
            if path.name == "manifest.json":
                continue
            raw = path.read_bytes()
            rebuilt = dumps_chart(load_chart(path)).encode("utf-8")
            if raw != rebuilt or fingerprint(raw) != a["file/"+path.stem]:
                raise ValueError("Cross-runtime file replay mismatch: " + path.name)
    print("DLR_RUNTIME_PARITY_OK", len(a), "12 file replays")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("generate","compare"))
    p.add_argument("left", type=Path)
    p.add_argument("right", type=Path, nargs="?")
    args = p.parse_args()
    if args.mode == "generate":
        generate(args.left)
    else:
        compare(args.left, args.right)
