"""Locate the first divergence on 27 plates, retaining readings separately from rules."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jingwei-forks-2809-r1.json"
PRIOR = runpy.run_path(str(HERE / "jingwei-union-2806-r1.py"))
M = PRIOR["B"]["M"]
G, B = M["G"], M["B"]
# In each reading: upper 4321 followed by lower 4321. No rectangular fill from the other image.
READ = [
    ("丁卯3", 46, "亥丑卯巳丑卯巳丁", "亥丑□巳丑卯□丁"),
    ("丁卯9", 47, "亥未卯亥未卯亥丁", "亥未卯亥未卯亥丁"),
    ("戊辰7", 49, "辰戌巳亥戌辰亥戊", "辰戌巳亥戌辰亥戊"),
    ("庚午3", 52, "寅辰辰午辰午午庚", "寅辰□午辰午□庚"),
    ("庚午5", 52, "戌寅子辰寅午辰庚", "戌寅子辰寅午辰庚"),
    ("癸酉6", 58, "亥辰卯申辰酉申癸", "亥辰卯申辰酉申癸"),
    ("己卯3", 70, "亥丑卯巳丑卯巳己", "亥丑卯巳丑卯巳己"),
    ("己卯9", 71, "亥未卯亥未卯亥己", "亥未卯亥未卯亥己"),
    ("庚辰3", 72, "子寅辰午寅辰午庚", "子寅辰午寅辰午庚"),
    ("癸未5", 78, "亥卯巳酉卯未酉癸", "亥卯巳酉卯未酉癸"),
    ("甲申5", 80, "子辰午戌辰申戌甲", "子辰午戌辰申戌甲"),
    ("乙酉6", 82, "亥辰午亥辰酉亥乙", "亥辰午亥辰酉亥乙"),
    ("己丑5", 90, "巳酉亥卯酉丑卯己", "巳酉亥卯酉丑卯己"),
    ("庚寅5", 92, "午戌子辰戌寅辰庚", "午戌子辰戌寅辰庚"),
    ("辛卯3", 94, "亥丑午申丑卯申辛", "亥丑午申丑卯申辛"),
    ("辛卯9", 95, "亥未□寅未卯寅辛", "亥未午寅未卯寅辛"),
    ("甲午3", 100, "寅辰戌子辰午子甲", "寅辰□子辰午子甲"),
    ("戊戌7", 109, "戌辰巳亥辰戌亥戊", "戌辰巳亥辰戌亥戊"),
    ("己亥9", 111, "未卯卯亥卯亥亥己", "未卯卯亥卯亥亥己"),
    ("癸卯3", 118, "亥丑酉亥丑卯亥癸", "亥丑酉亥丑卯□癸"),
    ("甲辰3", 120, "子寅戌子寅辰子甲", "子寅戌子寅辰□甲"),
    ("甲辰5", 120, "申子午戌子辰戌甲", "申子午戌子辰戌甲"),
    ("甲辰8", 121, "寅酉子未酉辰未甲", "寅酉子未酉辰未甲"),
    ("己酉5", 130, "丑巳亥卯巳酉卯己", "丑巳亥卯巳酉卯己"),
    ("乙卯3", 142, "亥丑子寅丑卯寅乙", "亥丑子寅丑卯寅乙"),
    ("乙卯6", 142, "巳戌午亥戌卯亥乙", "巳戌午亥戌卯亥乙"),
    ("乙卯9", 143, "亥未子申未卯申乙", "亥未子申未卯申乙"),
]


def beats(a, b):
    return M["OVER"][M["ELEM"][a]] == M["ELEM"][b]


def harm(x, d, thief, omit_start=False, include_home=False, measure="each"):
    marks = []
    for offset in range(-d+int(omit_start), int(include_home)):
        spot = M["shift"](x, offset)
        group = spot + "".join(g for g in G if M["HOME"][g] == spot)
        hits = "".join(y for y in group if (beats(y, x) if thief else beats(x, y)))
        if measure == "branch":
            hits = spot if spot in hits else ""
        elif measure == "place":
            hits = spot if hits else ""
        if hits:
            marks.append(spot + "=" + hits)
    return marks, sum(len(s.split("=")[1]) for s in marks)


def choose(day, d):
    upper, lower, thief, attack = M["analyze"](day, d)
    positions = [int(i) for i in (thief or attack)]
    raw = "".join(upper[i-1] for i in positions)
    same = [i for i in positions if (B.index(upper[i-1])-G.index(day[0])) % 2 == 0]
    eligible = same or positions
    stems = {}
    for i in positions:
        x = upper[i-1]
        start = M["shift"](x, -d)
        assert start == M["HOME"].get(lower[i-1], lower[i-1])
        if x in stems:
            stems[x]["positions"].append(i)
            continue
        marks, count = harm(x, d, bool(thief))
        stems[x] = dict(positions=[i], ground=start, rank="孟仲季"[(B.index(start)-2) % 3],
                        marks=marks, depth=count)
    keep = list(dict.fromkeys(upper[i-1] for i in eligible))
    highest = min(("孟仲季".index(stems[x]["rank"]) for x in keep), default=None)
    deep = max((stems[x]["depth"] for x in keep), default=None)
    return dict(upper=upper, lower=lower, thief=thief, attack=attack, raw=raw,
                same_positions=same, eligible="".join(keep), choices=stems,
                by_rank="".join(x for x in keep if "孟仲季".index(stems[x]["rank"]) == highest),
                by_depth="".join(x for x in keep if stems[x]["depth"] == deep))


def vary(d, q, x, other):
    assert len(q["eligible"]) == 2 and set(q["eligible"]) == {x, other}
    trials = []
    for omit, end, unit in product((False, True), (False, True), ("each", "place", "branch")):
        a, b = [harm(c, d, bool(q["thief"]), omit, end, unit)[1] for c in (x, other)]
        trials.append(">" if a > b else "<" if a < b else "=")
    return "".join(trials)


def replay():
    earlier = PRIOR["replay"]()
    assert earlier == json.loads(PRIOR["DATA"].read_bytes())
    old = {r["key"]: r for r in earlier["rows"] if r["G"] != r["model_2524"]}
    l = json.loads((DATA.parent / "licheng-61-2777-r1.json").read_bytes())
    lc = {r["day"]+str(r["ju"]): r for r in l["rows"]}
    hits = json.loads((DATA.parent / "licheng-overlays-2795-r1.json").read_bytes())["hits"]
    assert list(old) == [v[0] for v in READ]
    out = []
    for label, p, j, g in READ:
        r = old[label]
        loc = r["location"]
        assert p == loc["j"] and len(j) == len(g) == 8
        day, ju = label[:2], int(label[2:])
        d = (1-ju) % 12
        q = choose(day, d)
        expected = q["upper"][::-1] + q["lower"][::-1]
        for a, b, e in zip(j, g, expected, strict=True):
            assert a in ("□", e) and b in ("□", e) and e in (a, b)
        t, m = r["G"], r["model_2524"]
        x, y = t[0], m[0]
        assert x != y and t == M["chain"](x, d) and m == M["chain"](y, d)
        assert x in q["raw"] and y in q["by_depth"]
        if x not in q["eligible"]:
            kind = "outside_parity"
        elif len(q["by_rank"]) > 1:
            assert len(q["by_depth"]) == 2
            kind = "both_tie"
        elif x == q["by_rank"]:
            assert y == q["by_depth"]
            kind = "rank_vs_depth"
        else:
            assert q["by_rank"] == q["by_depth"] == y
            kind = "neither"
        trial = vary(d, q, x, y) if kind != "outside_parity" else None
        i = (loc["j_title"]-40)//2
        v, no = 733+i//5, i%5*12+ju
        entry, = [h for h in hits[str(v)] if h.startswith(str(no)+":")]
        _, line, pair = entry.split(":")
        assert M["shift"](pair[1], d) == pair[0]
        out.append(dict(key=label, d=d, kind=kind, observed_JG=[j, g],
                        plate_JG=r["plate_JG"], printed=t, prior_model=m, calculation=q,
                        lc_diagram=lc[label]["diagram"], lc_image=lc[label]["witness"],
                        lc_phrase=[v, int(line), pair], depth_trials=trial))
    assert Counter(x["kind"] for x in out) == {
        "rank_vs_depth": 23, "both_tie": 2, "neither": 1, "outside_parity": 1}
    assert Counter(bool(x["calculation"]["thief"]) for x in out) == {True: 20, False: 7}
    assert sum(bool(x["calculation"]["thief"]) for x in out if x["kind"] == "rank_vs_depth") == 16
    assert [x["key"] for x in out if x["kind"] == "both_tie"] == ["戊辰7", "戊戌7"]
    assert [x["key"] for x in out if x["kind"] == "neither"] == ["乙卯6"]
    assert [x["key"] for x in out if x["kind"] == "outside_parity"] == ["乙酉6"]
    assert [x["key"] for x in out if x["printed"] != x["lc_diagram"]] == ["丁卯3", "乙卯6"]
    assert [x["key"] for x in out if x["printed"][0] != x["lc_phrase"][2][0]] == ["乙卯6"]
    assert [x["key"] for x in out if x["lc_diagram"][0] != x["lc_phrase"][2][0]] == ["丁卯3"]
    assert not any(">" in (x["depth_trials"] or "") for x in out)
    assert sum(x["depth_trials"] == "<"*12 for x in out if x["kind"] == "rank_vs_depth") == 17
    assert [sum(x["observed_JG"][i].count("□") for x in out) for i in (0, 1)] == [1, 7]
    assert [k for k, v in old.items() if v["lesson"]] == ["庚寅5", "戊戌7"]
    assert M["ELEM"]["辰"] == M["ELEM"]["戌"] and not beats("辰", "午") and not beats("午", "戌")
    assert beats("戊", "亥") and beats("亥", "巳") and not beats("巳", "亥")
    return dict(order="two rows, each 4321 in the scan and 1234 in calculation",
                trial_order="omit start False/True, include end False/True, each/place/branch",
                trial_sign="printed relative to prior initial", rows=out)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 27 diverging first choices / 54 linked triples / 216 lesson sites / 312 trials")
