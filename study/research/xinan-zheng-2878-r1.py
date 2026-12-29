"""Compare Zheng's own daily cells to Lu, a dated title and two guide diagrams."""
from datetime import date, timedelta
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("jiashen-print-2872-r1.py")))
G, read, need, cycle, Q = [J[k] for k in ("G","read","need","cycle","Q")]
T = Q["T"]


def data():
    return read("xinan-zheng-2878")


def check_xinsi(d):
    starts = [date(1641,*p) for p in d["starts_1641"]]
    lengths = tuple((b-a).days for a,b in zip(starts,starts[1:]))
    prior, restricted = J["xinsi"](J["source"]())
    need(starts[0] == G["period"](1641) and lengths in prior and [lengths] == restricted,
         "months from printed new moons")
    old = read()["table_1641"]
    need(len(d["p270"]) == len(old) == 8, "eight columns")
    dates = {}
    for (name,m,k,l,n), (term,lm,upper,lower) in zip(d["p270"],old):
        z = date(1641,m,k)
        lu = starts[l-1] + timedelta(days=lower-1)
        need([name,l,n] == [term,lm,upper] and starts[l-1]+timedelta(days=n-1) == z,
             "Zheng and Lu")
        need(Q["qi"](1641,T.index(name))[0].date() == lu, "mean qi")
        dates[name] = z, lu
    q = d["qian_title"]
    titled = starts[q["month"]-1] + timedelta(days=q["day"]-1)
    need(q["term"] == "春分" and q["day"] == 12 and
         (titled,cycle(titled)) == (dates["春分"][1],"丁巳"), "Qian title")
    z, lu = dates["雨水"]
    x = next(r for r in G["rows"]() if r["name"] == "新安")
    o = next(r for r in read()["observations"] if r["name"] == "新安")
    need(z.isoformat() == x["date"] and z < lu and cycle(z) == x["day"] == o["day"],
         "guide day")
    need(x["hour"] == o["hour"] == "未", "guide hour")
    charts = {g:G["forward"](o["day"],o["hour"],g) for g in "子亥"}
    need(charts["子"] == o["upper"] != charts["亥"], "whole-day advance")
    need(G["inverse"](o["day"],o["hour"],o["upper"]) == ["子"], "unique general")
    return dict(lengths=lengths, dates=dates, charts=charts)


def check_jiashen(d):
    old = J["source"]()
    p = J["collate"](old)
    p["立春"] = J["earlier"](old)
    days = J["months"](old)
    base = date.fromisoformat(read("jiashen-calendar-2863")["month_chain_start"])
    a = d["p276"] + d["p277"]
    need([r[0] for r in a] == T[3:] + ["冬至"] and len(d["p276"]) == 10, "span")
    need(d["pending"] == ["小寒","大寒"], "unread January")
    overlap, unlisted = [], {}
    for name,m,k,l,n in a:
        z = date(1644,m,k)
        expected = base+timedelta(days=n-1) if name=="立春" else days[l,n]
        need(z == expected and (name != "立春" or l == 12), "lunar day")
        if name in p:
            need(p[name][0] == z, "transcribed upper row")
            overlap.append(name)
        else:
            stamp = Q["qi"](1644,T.index(name) or 24)[0]
            need(z == stamp.date(), "check the new comparison")
            unlisted[name] = z
    need(len(overlap)==18 and set(p)-set(overlap)=={"大寒"}, "Lu overlap")
    need(list(unlisted)==["夏至","大暑","大雪","冬至"], "do not fill Lu")
    prev = next(r for r in G["rows"]() if r["name"]=="广陵前邻")
    first = date.fromisoformat(prev["date"])
    need(p["立春"][0] < first == p["立春"][1] and
         prev["build"]=="丑寅" and prev["target"]=="子", "same day is inconclusive")
    return dict(shared=len(overlap), unlisted=unlisted)


def verify(d=None):
    d = data() if d is None else d
    return check_xinsi(d), check_jiashen(d)


if __name__ == "__main__":
    print(verify())
