"""Hold the chart's initial branch fixed before testing the next two steps."""
from pathlib import Path
import runpy

G = runpy.run_path(str(Path(__file__).with_name("xunqi-grid-2884-r1.py")))
R, Q, B, need, form = [G[k] for k in ("R", "Q", "B", "need", "form")]
TABLES = R["TABLES"]


def data():
    return R["read"]("chart-order-2885-r1.json")


def valid(v):
    return len(v) == 3 and set(v) <= set(B)


def sequence(initial, step):
    return "".join(R["move"](initial, step*i) for i in range(3))


def survey(tables):
    G["survey"](tables)  # guard the book identifiers, all 720 headings and all repeats
    keys = {}
    swapped = set()
    for k in tables["K"]:
        vs = {t[k] for t in tables.values()}
        if len(vs) == 2 and all(valid(v) for v in vs):
            x, y = sorted(vs)
            if x[0] == y[0] and x[1:] == y[2:0:-1]:
                swapped.add(k)
        a = Q["analyze"](k)
        if a["layer"] in ("贼","克") and a["delta"] not in (0,6):
            keys[k] = a
    counts, mismatches, disallowed = {}, {}, {}
    for book, table in tables.items():
        read = 0
        errs, starts = {}, set()
        for k, a in keys.items():
            v = table[k]
            if not valid(v):
                continue
            read += 1
            if v[0] not in a["eligible"]:
                starts.add(k)
            expected = sequence(v[0], a["delta"])
            if v != expected:
                errs[k] = (v, expected)
        counts[book] = [len(keys),read,read-len(errs),len(errs),len(starts)]
        mismatches[book] = errs
        disallowed[book] = starts
    return counts, mismatches, disallowed, swapped


def expand(groups):
    rows = {}
    for names, actual, other in groups:
        for k in names.split():
            need(k not in rows, "double count")
            rows[k] = (actual, other)
    return rows


def verify(d=None):
    if d is None:
        d = data()
    counts, errors, starts, swapped = survey(TABLES)
    need(counts == d["counts"], "controlled population")
    need(starts == {"K":{"戊午9","戊戌9"}, "T":set(), "D":set(), "F":{"己未9"}},
         "suitability of initial")
    shared = expand(d["pairs"])
    need(len(shared) == 7, "shared exceptions")
    for book in "KTDF":
        need(errors[book] == (expand(d["pairs"] + d["kt_extra"][book])
                              if book in "KT" else {}), "exceptions "+book)
    need(set(errors["K"]) & set(errors["T"]) == set(shared), "intersection")
    for k, (x,y) in shared.items():
        need(R["table"](k) == [x,x,y,y], "swap")
    k, v, w = d["exception"]
    need(k == "乙未1" and R["table"](k) == [v,w,v,v] and
         swapped == set(shared) | {k}, "fu yin handled separately")
    four = {k for k, (x,y) in shared.items() if x == "巳酉丑"}
    need(len(four) == len(d["cases"]) == 4 and four == {r[0] for r in d["cases"]},
         "two shared headings")
    for k,u,positions in d["cases"]:
        a = Q["analyze"](k)
        need(a["positions"] == positions and a["eligible"] == "巳" and
             a["delta"] == 8 and form(k[:2],8)[1] == u, "same initial, different origins")
        need(R["table"](k[:2]+"9").count("巳酉丑") == 0, "opposite movement")
    need(set(shared) & set(G["data"]()["disagreements"]) == {"乙丑5"}, "effect on xunqi")
    for i, table in enumerate(TABLES.values()):
        need({k for k,v in table.items() if v=="巳酉丑"} == (four if i<2 else set()),
             "not a general convention")
        need(sum(k[2:]=="5" and v=="巳丑酉" for k,v in table.items()) == [8,7,12,12][i],
             "other cases of the fifth position")
    return counts, sorted(swapped)


if __name__ == "__main__":
    print(verify())
