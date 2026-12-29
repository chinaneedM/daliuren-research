"""Cross-check day columns without turning ritual hours into solar terms."""
from datetime import date, timedelta
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("jiashen-print-2872-r1.py")))
read, need, cycle, Q = [J[k] for k in ("read", "need", "cycle", "Q")]
C, T = Q["C"], Q["T"]


def data():
    return read("wanli-solstice-2877")


def verify(d=None):
    if d is None:
        d = data()
    omitted = read("lu-omissions-2875")
    solstices, firsts = {}, {}
    named = []
    for year, juan, first, rite, explicit, hour, stamp, day in d["witness"]:
        t, gz, _, _ = Q["qi"](year, 12)
        need(t.isoformat() == stamp and gz == rite == cycle(t.date()), "date against rite")
        need((C.index(rite)-C.index(first)) % 60 + 1 == day <= 30, "month count")
        need((explicit, hour) == ((False, "卯") if year == 1601 else (True, None)),
             "keep the hour with the rite")
        if explicit:
            named.append(year)
        solstices[year] = (juan, day)
        firsts[year,5] = t.date()-timedelta(days=day-1)
    need(list(solstices) == [1600,1601,1602,1604,1608] and
         [v[0] for v in solstices.values()] == [347,359,372,396,446], "juan")
    y, j, new = d["month_6"]
    start = firsts[1601,5]
    length = (C.index(new)-C.index(cycle(start))) % 60
    need((y, j, length) == (1601,360,29), "next month")
    firsts[1601,6] = start + timedelta(days=length)
    pairs = {}
    for year, term, page, m, day, lm, ld, printed in d["observations"]:
        z = date(year + int(m == 1), m, day)
        need(page == 188+2*(z.year-1600)+int(m>6), "printed index")
        i = T.index(term)
        t, gz, _, _ = Q["qi"](year, i if i >= 3 else i+24)
        delta = (t.date()-z).days
        key = (year, term)
        need(key not in pairs, "duplicate")
        pairs[key] = delta
        if (year,lm) in firsts:
            need(z == firsts[year,lm] + timedelta(days=ld-1), "lunar date")
        if term == "夏至":
            need(lm == 5 and ld+delta == solstices[year][1], "summer")
        if printed is not None:
            need(printed == [ld,ld+delta] and delta != 0, "Lu upper / lower")
        if year in (1601,1608):
            same = next(ts for ys,ts in omitted["listed"] if year in ys)
            skip = omitted["additional"].get(str(year), [])
            need((printed is None) == (term in same+skip), "table absence")
            need((delta == 0) == (term in same), "text claim")
    need(len(pairs) == 13 and all((y,"夏至") in pairs for y in solstices), "coverage")
    for year in (1601,1608):
        line = next(row for row in omitted["pages"] if row[1]<=year<row[1]+len(row[2]))
        missing = [t for y,t,*_,p in d["observations"] if y==year and p is None]
        need(len(missing) == line[3][year-line[1]], "count omitted, never fill")
    # The two remote winter dates straddle a month and a civil year.
    late = [date(y+int(m==1),m,k)-timedelta(days=l-1)
            for y,_,_,m,k,h,l,_ in d["observations"] if y==1608 and h==11]
    need(late == [date(1608,12,7)]*2, "winter month")
    return dict(named=named, month6=firsts[1601,6], deltas=pairs,
                printed=sum(row[-1] is not None for row in d["observations"]))


if __name__ == "__main__":
    print(verify())
