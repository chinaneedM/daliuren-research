"""Targeted historical tests. A missing position is not a repeated branch."""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = runpy.run_path(str(HERE / "daquan-charts-2852-r1.py"))
Q, read = P["Q"], P["read"]
B, S, move, over = Q["BRANCHES"], Q["STEMS"], Q["advance"], Q["over"]
M = read("daquan-charts-2852-r1.json")["plates"]
TABLES = {b: {k: r[0] for k, r in P["expand"](b,M[b]).items()} for b in "KTD"}
TABLES["F"] = P["K"]["combine"](read("cuiyan-full-2851-r1.json")["cells"])


def load():
    return read("xiang-roles-r5.json")


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def table(key):
    return [t[key] for t in TABLES.values()]


def form(day, d):
    key = day + str(1+(-d)%12)
    a = Q["analyze"](key)
    u = "".join(x[0] for x in a["lessons"])
    need(a["delta"] == d, "orientation")
    return key, u, a["layer"], "".join(dict.fromkeys(x for x in u if
                                                    over(x,day[0]) or over(day[0],x)))


def surveyed():
    separate, same, inverted = {}, {}, {}
    for day in Q["CYCLE"]:
        stem, branch = day
        yang = S.index(stem)%2 == 0
        common = Q["HOMES"][stem] == branch
        for d in range(12):
            key, u, layer, distant = form(day,d)
            if d == 0 or layer != "无":
                continue
            if common:
                first = move(u[0],2) if yang else move(u[3],-2)
                trials = inverted if d == 6 else same
                trials[key] = (first+u[0]*2, distant)
            elif len(set(u)) == 3 and not distant:
                first = move(S[(S.index(stem)+5)%10],d) if yang else move(branch,4)
                separate[key] = (first+u[0]*2, None if yang else move(first,d))
    return separate, same, inverted


def exemplars(d):
    examples = d["examples"]
    need(len(examples) == 12 and "".join(TABLES) == d["plates"] == "KTDF", "examples")
    keys = []
    for loc, day, g, h, basis, first, middle, end, mode in examples:
        k, u, layer, _ = form(day,(B.index(g)-B.index(h))%12)
        need(layer == "无", "direct conflict")
        keys.append(k)
        if loc == "V观月":
            need((g,h,u,first+middle+end) == ("酉","亥","巳卯巳卯","酉酉酉"), "word order")
            need(table(k) == ["丑巳巳"]*4, "incompatible chart")
            continue
        if loc == "A10":
            need(middle is None and end == u[0] and mode == "省中", "omitted middle")
        elif loc == "A11己":
            need(middle is end is None and mode.startswith("更无取处"), "no extra move")
        else:
            need(middle == end == u[0], "shared role")
        need(table(k)[:3] == [first+u[0]*2]*3, "three-position comparator")
    need(keys == ["戊午12","丁酉3","丙辰12","甲寅4","丁未3","己未11","甲寅4","丁未10",
                  "己未11","庚申10","己未11","己未3"], "examples by input")
    need([tuple(r[2:4]) for r in examples if r[1] == "己未"] ==
         [("亥","酉"),("酉","未"),("亥","酉"),("酉","亥")], "same chart is not same input")
    return keys


def wheel(w):
    r4 = read("xiang-predicates-r4.json")["cart"]
    web = r4["lists"]
    change = [(i+1,a,b) for i,(a,b) in enumerate(zip(w["six"],web["six"],strict=True))
              if a != b]
    need(change == [(5,"己酉","己丑")], "facsimile is not the electronic reading")
    need(w["seven"] == web["seven"] and w["special"] == "卯酉子" and
         w["example"] == web["example"], "second group")
    old = set(r4["plate_days"])
    for book in TABLES.values():
        need({day for day in Q["CYCLE"] if book[day+"6"] == "卯戌巳"} == old,
             "fixed direction")
    img = set(w["six"]) | {w["example"]}
    need(img-old == {"己酉","辛巳"} and old-img == {"己丑","癸卯"}, "exceptions")
    need(table("己酉6") == ["亥午丑"]*4 and table("己丑6") == ["卯戌巳"]*4,
         "negative control")
    need(all(table(day+"7") == ["卯酉卯"]*4 for day in w["seven"]), "different ending")
    return len(img & old), len((set(web["six"]) | {web["example"]}) & old)


def verify(d=None):
    d = load() if d is None else d
    exemplars(d)
    separate, same, inverted = surveyed()
    need(len(separate) == 9 and sum(y is not None for x,y in separate.values()) == 6, "bieze")
    need(all(table(k) == [x]*4 and x[0] != y for k,(x,y) in separate.items()), "bieze lookup")
    need(len(same) == 16 and sum(k[0] in "甲庚" for k in same) == 6, "bazhuan")
    changed = {k:r for k,(x,r) in same.items() if r}
    need(set(changed) == {"甲寅4","甲寅9","己未3","己未11","庚申2","庚申8","庚申10"},
         "remote alternatives")
    need(all(len(r) == 1 and all(v[0] != r for v in table(k))
             for k,r in changed.items()), "does a chart prefer the remote branch?")
    bad = [(k,b,t[k]) for k,(seq,_) in same.items() for b,t in TABLES.items() if t[k] != seq]
    need(bad == [("甲寅4","F","亥丑丑")], "retain variant")
    need(set(inverted) == {"丁未7","己未7"} and table("丁未7") ==
         ["巳丑丑","巳丑巳","巳丑丑","巳丑丑"] and table("己未7") == ["巳丑丑"]*4,
         "opposition separately")
    need([k for k,(x,r) in same.items() if len(set(x)) == 1] == ["己未11"], "single location")
    for day in Q["CYCLE"]:
        if day[0] in "甲癸":
            need(table(day+"1") == [("寅巳申" if day[0]=="甲" else "丑戌未")]*4, "stationary")
    return dict(bieze=len(separate), bazhuan=len(same), distinct=len(changed),
                variance=bad, wheel=wheel(d["wheel"]))


if __name__ == "__main__":
    print(verify())
