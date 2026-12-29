"""Day-level test of Lu's tabulation. Nothing in this module sets a runtime rule."""
from datetime import date, timedelta
from itertools import product
import runpy
from pathlib import Path

G = runpy.run_path(str(Path(__file__).with_name("guide-month-2869-r1.py")))
Q, read, need = G["Q"], G["read"], G["need"]
C, B, T = Q["C"], Q["B"], Q["T"]


def source():
    return read("jiashen-print-2872")


def cycle(d):
    return C[(d - date(2000, 1, 7)).days % 60]


def months(d):
    chain = read("jiashen-calendar-2863")["month_chain"][1:]
    cur = date(1644, 2, 8)
    out = {}
    for m, (label, gz, length) in enumerate(chain, 1):
        need((str(m), cycle(cur)) == (label, gz) and length in (29, 30), "month anchor")
        for k in range(1, length + 1):
            out[m, k] = cur
            cur += timedelta(days=1)
    need(len(chain) == 12 and cur == date(1645, 1, 28), "last day")
    need([cycle(out[m, 1]) for m in range(1, 5)] == d["qing"]["months"], "Shizu")
    for m, gz in d["wang"]["jiashen"].items():
        need(cycle(out[int(m), 1]) == gz, "Wang")
    return out


def earlier(d):
    cal = read("jiashen-calendar-2863")
    base = date.fromisoformat(cal["month_chain_start"])
    _, stem_branch, length = cal["month_chain"][0]
    need(cycle(base) == stem_branch and base + timedelta(days=length) == date(1644,2,8),
         "prior month")
    record = d["previous"]
    need((record["regnal"], record["term"], record["month"]) == (16,"立春",12), "table")
    z, lu = [base + timedelta(days=record[key]-1) for key in ("zheng","lu")]
    stamp, gz, _, _ = Q["qi"](1644,3)
    past = read("datong-pingqi-2864")["lichun_boundary"]
    need((z.isoformat(), lu.isoformat()) == (past["modern_reference"][:10], past["stamp"][:10])
         and stamp.date() == lu and cycle(lu) == gz == "丁亥", "prior-year dates")
    first = next(r for r in G["rows"]() if r["name"] == "广陵前邻")
    need((lu.isoformat(), first["hour"], first["pair"]) ==
         (first["date"], "酉","子亥") and 17 <= stamp.hour < 19, "same day, uncertain time")
    return z, lu


def xinsi(d):
    w = d["wang"]["xinsi"]
    first = G["period"](1641)
    need(cycle(first) == w["1"], "first")
    fits = []
    for l in product((29, 30), repeat=4):
        fn = lambda m: cycle(first + timedelta(days=sum(l[:m-1])))
        if fn(2) == w["2"] and fn(5) == w["5"]:
            fits.append(l)
    possible = [l for l, result in G["calendar"](read()["table_1641"])
                if all(y == 0 for _, y in result)]
    return fits, [l for l in fits if l[:3] in possible]


def collate(d):
    days = months(d)
    other = {T[r["index"]]: r for r in read("datong-pingqi-2864")["nanming_1644"]}
    printed = {}
    for term, z_m, z_d, lu_m, lu_d in d["table"]:
        need(term not in printed, "duplicate")
        need(lu_m is None if term != "立夏" else lu_m == 4, "month notation")
        z = days[z_m, z_d]
        lu = days[lu_m if lu_m is not None else z_m, lu_d]
        i = T.index(term)
        stamp, gz, _, _ = Q["qi"](1645 if i == 2 else 1644, i)
        need((lu, cycle(lu)) == (stamp.date(), gz), "Lu and mean qi")
        if term in other:
            r = other[term]
            need(z.isoformat() == r["record_date"] == r["modern_reference"][:10], "Nanming")
            need(stamp.isoformat() == r["pingqi"], "old calculation")
        printed[term] = (z, lu)
    need(list(printed) == [T[i] for i in [*range(4, 12), 13, *range(15, 23), 2]], "headings")
    need(set(other) - set(printed) == {"大雪", "小寒"} and len(other) == 11, "overlap")
    return printed


def verify(d=None):
    d = source() if d is None else d
    p = collate(d)
    gap = [(lu-z).days for z, lu in p.values()]
    need(gap == [1,2,2,2,2,2,2,1,-1,-1,-2,-2,-1,-2,-2,-2,-2,1], "signed dates")
    days = months(d)
    near = [days[2, 27], days[2, 28], days[2, 29], days[3, 1]]
    need([cycle(t) for t in near] == ["丙戌","丁亥",d["qing"]["festival"],"己丑"], "festival")
    need(p["清明"] == (near[0], near[2]), "date pair")
    need(all(cycle(t) != "丁亥" for (m, _), t in days.items() if m == 1), "no original day")
    case = {r["name"]: r for r in G["rows"]()}
    for name, m, k in [("广陵后邻",2,28),("真定",3,18),("季大生",4,3),("日晕校读",5,2)]:
        need((days[m,k].isoformat(), cycle(days[m,k])) ==
             (case[name]["date"], case[name]["day"]), "case link")
    # Bracket each date using only actually printed endpoints. No inference within a day.
    for col in (0, 1):
        def day(term):
            return p[term][col]
        need(day("春分") < near[1] < day("谷雨") < days[3,18] <
             day("立夏") < days[4,3] < day("小满"), "two brackets")
        need(day("惊蛰") < near[1] < day("立夏"), "season")
        build = "卯" if near[1] < day("清明") else "辰"
        paired = B[(1-B.index(build)) % 12]
        need(paired == ("酉", "戌")[col], "pair by day")
    need([G["forward"]("丁亥", "酉", g) for g in "酉戌子"] ==
         ["未未亥亥","申酉子丑","戌丑寅巳"], "chart counterexample")
    need(p["芒种"][1] == days[5,2] and Q["qi"](1644, 11)[0].time().isoformat()
         == "11:46:03", "day vs time")
    fits, both = xinsi(d)
    need(len(fits) == 3 and both == [(29,30,30,29)], "conditional lengths")
    return dict(prior=[x.isoformat() for x in earlier(d)], days=len(p), overlap=sum(T.index(t) % 2 for t in p), gaps=gap,
                xinsi_by_anchor=fits, xinsi_conditional=both)


if __name__ == "__main__":
    print(verify())
    for term, (a, b) in collate(source()).items():
        print(term, a, cycle(a), b, cycle(b), (b-a).days)
