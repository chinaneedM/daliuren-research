"""WDL108. Keep observed labels separate from computed entries and uncertain numerals."""
import json
import runpy
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = runpy.run_path(str(HERE / "datong-annual-2866-r1.py"))
W = M["W"]
D = json.loads(M["D"].read_text(encoding="utf-8"))
PATH = HERE.parent / "data" / "datong-holdout-2867-r1.json"
STATIONS = "娵訾 降婁 大梁 實沈 鶉首 鶉火 鶉尾 壽星 大火 析木 星紀 玄枵".split()
GENERALS = "亥戌酉申未午巳辰卯寅丑子"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def read():
    return json.loads(PATH.read_text(encoding="utf-8"))


def observed(d):
    a = d["civil_anchor"]
    need(a["date"] == "1524-03-29" and (a["month"], a["day"]) == (2, 15), "anchor")
    rows = d["readings"]
    need(len(rows) == 12 and [r["month"] for r in rows if r["ke"] is None] == [1, 8, 10],
         "do not resolve ambiguous ink from the model")
    first = date.fromisoformat(a["date"]) - timedelta(days=rows[0]["days"] + 14)
    cycle = [W["S"][i % 10] + W["B"][i % 12] for i in range(60)]

    def gz(day):
        return cycle[(cycle.index("庚戌") + (day - date(1524, 3, 29)).days) % 60]

    for i, r in enumerate(rows):
        n = i + 1
        need((r["month"], r["page"], r["station"]) == (n, 7 + 2*n, STATIONS[i]), "order")
        need(1 <= r["day"] <= r["days"] and r["days"] in (29, 30), "month")
        need(r["days"] == (30 if n in (1, 2, 4, 6, 9, 11) else 29), "month lengths")
        need(r["candidates"] == {1: ["三", "二"], 8: ["二", "一"], 10: ["三", "二"]}.get(n, []),
             "uncertainty")
        at = first + timedelta(days=r["day"] - 1)
        need((gz(first), gz(at)) == (r["first"], r["ganzhi"]), "cyclic date")
        yield r, at.isoformat()
        first += timedelta(days=r["days"])


def predicted(reverse=True):
    # Key by computed winter year and position, not by civil-year string.
    by = {(y, x["general"]): x for y in (1524, 1525) for x in M["solve"](y, D, reverse)}
    for i, name in enumerate(GENERALS):
        year = 1524 + (i >= 10)
        x = by[year, name]
        if i >= 10 and reverse:
            independent_winter = W["cross"](year, name)
            need(all(x[k] == independent_winter[k] for k in ("day", "stamp", "ke")), "winter")
        yield x


def compare(d, reverse=True, approximate_96=False):
    results = []
    for (r, civil), x in zip(observed(d), predicted(reverse), strict=True):
        date_ok = (civil, r["ganzhi"]) == (x["stamp"][:10], x["day"])
        hour_ok = date_ok and x["ke"][:-2] == r["hour"]
        digit = x["ke"][-2]
        if approximate_96:
            # A countermodel on the same time of day. No change to the historical rate.
            digit = "初一二三"[int(x["stamp"][14:16]) // 15]
        exact = None if r["ke"] is None else hour_ok and digit == r["ke"]
        results.append(dict(month=r["month"], date=civil, general=x["general"],
                            winter_year=x["year"], computed=x["stamp"], day=x["day"],
                            label=x["ke"][:-2]+digit+"刻", date_ok=date_ok,
                            hour_ok=hour_ok, fine_ok=exact))
    return results


def totals(rows):
    return [sum(r[k] is True for r in rows) for k in ("date_ok", "hour_ok", "fine_ok")]


def verify(d=None):
    d = read() if d is None else d
    right, direct = compare(d), compare(d, False)
    need(totals(right) == [12, 12, 9] and totals(direct) == [8, 6, 5], "calendar labels")
    need([r["month"] for r in direct if not r["hour_ok"]] == [2,3,4,8,9,10], "reversal")
    need([r["month"] for r in right if r["fine_ok"] is not None] == [2,3,4,5,6,7,9,11,12],
         "scope")
    need(right[-1]["date"] == "1525-01-25" and right[0]["date"] == "1524-02-25", "year")
    return dict(annual=totals(right), no_reverse=totals(direct),
                quarter_hour=totals(compare(d, approximate_96=True)))


if __name__ == "__main__":
    print(verify())
