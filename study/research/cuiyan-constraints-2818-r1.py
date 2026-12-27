"""Filter candidate keys by printed examples without importing a table as the author's rule."""
from collections import Counter
from itertools import product
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/cuiyan-constraints-2818-r1.json"
V = runpy.run_path(str(HERE / "cuiyan-other-cases-2817-r1.py"))
A, M, F, B, G = V["A"], V["M"], V["F"], V["B"], V["G"]
WIT = {
    "C39": 6257, "C46": 6258, "C58": 6259, "C63": 6260, "C72": 6261,
    "C73": 6262, "C75": 6263, "C77": 6264, "C83": 6265, "C89": 6266,
    "C100": 6267, "C104": 6268, "C105": 6269, "C107": 6270, "C108": 6271,
    "C118": 6272, "C140": 6273, "C154": 6274, "C190": 6275, "C205": 6276,
    "C206": 6277, "C208": 6278, "C210": 6279, "C222": 6280, "C223": 6281,
    "C227": 6282, "C232": 6283, "F202": 6284, "F203": 6285, "F204": 6286,
    "F210": 6287, "F212": 6288,
    "S1": 3789, "S2": 5705, "S3": 211, "S4": 788,
}
# Conditions. No single-step inversion for the special fuyin transmission.
YI = [
    (39, "1.265", "伏吟", "", "辰卯子"),
    (46, "1.339", "干上", "卯", "丑子亥"),
    (58, "1.476", "时将", "卯子", ""),
    (75, "2.57", "干支", "子亥", ""),
    (100, "2.409", "支上", "子", ""),
    (105, "2.486", "干支", "巳辰", "辰巳午"),
    (140, "3.37", "常传", "", "丑戌未"),
    (154, "3.110", "支上", "未", "未亥卯"),
    (190, "3.359", "支上", "辰", "辰□□"),
    (223, "4.211", "支上", "子", ""),
    (227, "4.246", "支上", "辰", ""),
]
SINGLE = [
    ("甲子", 73, "2.27-28", "返吟", "", "寅申寅"),
    ("壬戌", 107, "2.512", "支上", "卯", "辰□寅"),
    ("丁巳", 108, "2.526", "常传", "", "酉辰亥"),
    ("戊子", 118, "2.653", "干上", "寅", "寅亥申"),
    ("癸卯", 140, "3.40", "干上", "酉", "未卯亥"),
    ("甲戌", 222, "4.207", "支上", "申", "□□寅"),
]
POSITION_ONLY = [
    ("戊申", 83, "2.163", "干支", "子卯", ""),
    ("甲申", 104, "2.476", "干支", "子午", ""),
    ("癸亥", 108, "2.524", "干支", "巳卯", ""),
    ("庚午", 232, "4.283", "返吟", "", ""),
]
GROUP = [
    ("甲", "辰午申", ["C63", "C210", "F204"], "1.545,4.111"),
    ("癸", "酉丑巳", ["C77"], "2.76"),
    ("壬", "午□□", ["C89"], "2.241"),
    ("戊", "子未寅", ["C205", "C206", "F202"], "4.88"),
    ("庚", "午辰寅", ["C208", "F203"], "4.104"),
]


def locate(day, page, lines, indicator, raw, seq):
    ds = []
    for d in range(12):
        upper = M["analyze"](day, d)[0]
        if indicator == "伏吟":
            ok = d == 0
        elif indicator == "返吟":
            ok = d == 6
        elif indicator == "常传":
            ok = d > 0 and M["chain"](seq[0], d) == seq
        elif indicator == "时将":
            ok = A["offset"](*raw) == d
        else:
            ok = {"干上": upper[0], "支上": upper[2], "干支": upper[::2]}[indicator] == raw
        if ok:
            ds.append(d)
    assert len(ds) == 1
    d = ds[0]
    q = F["choose"](day, d)
    possibles = []
    if seq and d:
        for x in q["eligible"]:
            t = M["chain"](x, d)
            if all(a == "□" or a == b for a, b in zip(seq, t, strict=True)):
                possibles.append(t)
    return dict(key=A["plate"](day, d), source=WIT["C"+str(page)], page=page, lines=lines,
                indicator=indicator, raw=raw, seq=seq, offset=d, upper=q["upper"],
                eligible=q["eligible"], compatible=possibles)


def census(plates, fixed):
    # Exhaust all eligible choices. The first three labels are the targeted counts.
    dp = Counter({(0, 0, 0, 0): 1})
    for k, r in plates.items():
        choices = [x for x in r["retained"] if k not in fixed or fixed[k] == x]
        assert choices
        labels = [A["C"]["label"](r, x) for x in choices]
        step = Counter()
        for v, count in dp.items():
            for label in labels:
                slot = ["见机", "察微", "复等", "季"].index(label)
                w = list(v)
                w[slot] += 1
                if w[slot] <= (53, 26, 3, 0)[slot]:
                    step[tuple(w)] += count
        dp = step
    return dp[(53, 26, 3, 0)]


def replay():
    other = V["replay"]()
    assert other == json.loads(V["DATA"].read_bytes())
    prev = json.loads(A["DATA"].read_bytes())
    counts = json.loads(A["C"]["DATA"].read_bytes())
    plates = {r["key"]: r for r in json.loads(A["C"]["A"]["DATA"].read_bytes())["rows"]}
    alternatives = {r["key"]: r for r in counts["hypothetical_single_changes"]}
    assert len(plates) == 82 and len(alternatives) == 24
    yi = [locate("乙卯", *r) for r in YI]
    assert [s["key"][2:] for s in yi] == "1 2 4 5 4 12 4 9 12 4 12".split()
    explicit = [locate(*r) for r in SINGLE]
    by_place = [locate(*r) for r in POSITION_ONLY]
    assert [r["key"] for r in by_place] == ["戊申6", "甲申3", "癸亥9", "庚午7"]
    assert [r["compatible"] for r in explicit] == [[s] for s in
        ["寅申寅", "辰酉寅", "酉辰亥", "寅亥申", "未卯亥", "午辰寅"]]
    assert all(r["key"] in alternatives for r in explicit+by_place)
    singles = {v["key"]: v["compatible"][0][0] for v in explicit}
    cases = {}
    for key, x in ([(r["key"], r["scan"]["trans"][0]) for r in prev["rows"]] +
                   [(k, other["rows"][i]["scan"][0]) for i, k in other["matches"].items()]):
        if key in alternatives:
            assert cases.setdefault(key, x) == x
    assert len(cases) == 6 and set(cases) & set(singles) == {"甲子7", "丁巳6"}
    groups, conditional = [], {}
    for g, seq, pages, lines in GROUP:
        d = A["offset"]("亥", "午") if g == "壬" else A["offset"](*seq[:2])
        assert seq.endswith("□□") or M["chain"](seq[0], d) == seq
        members = []
        for n in range(G.index(g), 60, 10):
            day = g+B[n % 12]
            k = A["plate"](day, d)
            q = F["choose"](day, d)
            assert seq[0] in q["by_rank"]
            members.append(dict(key=k, rank=q["by_rank"], depth=q["by_depth"]))
            if k in alternatives:
                conditional[k] = seq[0]
        groups.append(dict(stem=g, text=seq, sources=[WIT[s] for s in pages], lines=lines, members=members))
    assert len(conditional) == 8
    assert all(alternatives[k]["instead_of"] == x for evidence in (singles, cases, conditional)
               for k, x in evidence.items())
    assert [m["key"] for r in groups for m in r["members"] if len(m["rank"]) > 1] == ["戊辰6"]
    constraints = [("none", {}), ("cases", cases), ("including_examples", cases | singles),
                   ("including_groups", cases | singles | conditional)]
    limits = {}
    for name, fixed in constraints:
        remaining = [k for k in alternatives if k not in fixed]
        assignments = census(plates, fixed)
        assert assignments == len(remaining) * 8
        limits[name] = dict(remaining=remaining, assignments=assignments)
    assert [len(v["remaining"]) for v in limits.values()] == [24, 18, 14, 8]
    assert "乙卯6" in limits["including_groups"]["remaining"]
    trials = []
    for k, row in alternatives.items():
        d = (1-int(k[2:])) % 12
        q = F["choose"](k[:2], d)
        x = row["candidate"]
        result = []
        for omit, home, measure in product((False, True), (False, True), ("each", "place", "branch")):
            vals = {b: F["harm"](b, d, bool(q["thief"]), omit, home, measure)[1] for b in q["eligible"]}
            best = max(vals.values())
            status = ("below" if vals[x] < best else "tie" if list(vals.values()).count(best) > 1 else "sole")
            result.append(status)
        assert "sole" not in result
        trials.append(dict(key=k, alternate=x, tests=result))
    assert {r["key"]: r["tests"].count("tie") for r in trials if "tie" in r["tests"]} == {
        "甲午11": 3, "甲辰11": 3}
    return dict(witnesses=WIT, literal_non_days=["1.302", "3.177", "3.179"], yi=yi,
                explicit=explicit, position_only=by_place, groups=groups, conditional=conditional,
                cases=cases, single=singles, limits=limits, alternate_depth=trials)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 11 Yimao references / 6 examples / 5 groups / 82 keys -> 24,18,14,8 / 288 depth tests")
