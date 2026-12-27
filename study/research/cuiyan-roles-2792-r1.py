"""Test role precedence in Cuiyan against separately transcribed labels. No runtime import."""
from collections import Counter, defaultdict
from itertools import permutations, product
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/cuiyan-roles-2792-r1.json"
L = runpy.run_path(str(HERE / "licheng-bubei-2791-r1.py"))
Z, M = L["Z"], L["Z"]["M"]
ROLES = ["干阳", "干阴", "支阳", "支阴"]
SECTIONS = {153: "课体", 352: "断", 821: "断", 969: "天时", 1208: "引精蕴",
            1892: "断", 2075: "婚姻", 3139: "胎产", 3181: "胎产", 3804: "兵战",
            3887: "断", 3888: "婚姻", 4455: "胎产", 4958: "断", 4980: "兵战"}


def pair(u):
    assert len(u) == 4 and len(set(u)) == 3
    if u[0] == u[3]:
        return "14"
    assert u[1] == u[2]
    return "23"


def hard(day):
    return M["G"].index(day[0]) % 2 == 0


def lost(order, u):
    return int(max(pair(u), key=order.index))


def predict(day, u):
    return lost("1234", u), lost("1234" if hard(day) else "3412", u)


def void(day):
    first = M["shift"](day[1], -M["G"].index(day[0]))
    return M["shift"](first, -2) + M["shift"](first, -1)


def replay():
    volumes = json.loads(L["DATA"].read_bytes())["volumes"]
    rows = L["compare"](volumes)
    scope = {k: r["upper"] for k, r in rows.items() if r["scope"]}
    freq = Counter(("刚" if hard(day) else "柔") + pair(u) for (day, j), u in scope.items())
    assert sum(freq.values()) == 100 and len(freq) == 4
    examples = []
    for page, day, j, upper, role in [
            (32, "庚午", 3, "午辰辰寅", "支阳"), (32, "辛未", 10, "丑辰戌丑", "干阳"),
            (33, "甲午", 5, "戌午寅戌", "支阴"), (33, "乙未", 10, "未戌戌丑", "干阴")]:
        assert scope[day, j] == upper
        expected = 1 + ROLES.index(role)
        assert predict(day, upper)[1] == expected
        examples.append(dict(page=page, day=day, ju=j, upper=upper, missing=role, index=expected))
    orders = ["".join(p) for p in permutations("1234")]
    signatures = defaultdict(list)
    for p in orders:
        signatures[str(lost(p, "甲乙丙甲")) + str(lost(p, "甲乙乙丙"))].append(p)
    assert {k: len(v) for k, v in signatures.items()} == dict.fromkeys(["12", "13", "42", "43"], 6)
    fits = [(a, b) for a, b in product(orders, repeat=2)
            if all(lost(a if hard(e["day"]) else b, e["upper"]) == e["index"] for e in examples)]
    assert not any(a == b for a, b in fits)
    assert set(fits) == set(product(signatures["43"], signatures["12"]))
    assert all(lost(a if hard(d) else b, u) == predict(d, u)[1]
               for a, b in fits for (d, j), u in scope.items())
    candidates = [(d, j) for (d, j), u in scope.items()
                  if d[0] == "乙" and u[0] == "酉" and u[0] in void(d) and predict(d, u)[1] == 1]
    assert candidates == [("乙亥", 8)]
    checks = []
    for d, j, role, empty in [("乙亥", 8, "干阳", "申酉"), ("壬辰", 6, "支阴", "午未")]:
        u = scope[d, j]
        assert ROLES[predict(d, u)[1]-1] == role and void(d) == empty and u[0] in empty
        checks.append(dict(day=d, ju=j, upper=u, missing=role, void=empty))
    assert M["generals"]("壬", 7, "午") == "后玄"
    index = {(v["volume"], start): (n, pol) for v in volumes for start, n, pol in v["specific"]}
    events = []
    for (day, j), u in scope.items():
        row = rows[day, j]
        fixed, split = [ROLES[i-1] for i in predict(day, u)]
        def event(book, line, label, section):
            events.append(dict(book=book, line=line, day=day, ju=j, upper=u, pair=pair(u),
                               section=section, label=label, fixed=fixed, split=split))
        for n, pol in row["sides"]:
            event("直指", n, pol, SECTIONS[n])
        k = row["volume"], row["start"]
        if k in index:
            n, pol = index.pop(k)
            assert pol == "陽"
            event("立成", f"{k[0]}/{n}", "阳", "题" if n == k[1] else "解")
    assert not index and len(events) == 18
    assert {r["line"] for r in events if r["book"] == "直指"} == SECTIONS.keys()
    counts = {}
    for group, sections in [("直指课体及断", ["课体", "断"]), ("直指分类", ["天时", "婚姻", "胎产", "兵战"]),
                            ("精蕴另列", ["引精蕴"]), ("立成题解", ["题", "解"])]:
        subset = [e for e in events if e["section"] in sections]
        counts[group] = [len(subset)] + [sum(e[m][-1] == e["label"] for e in subset)
                                          for m in ("fixed", "split")]
    a, b = [next(e for e in events if e["line"] == n) for n in (1892, 3887)]
    assert a["section"] == b["section"] == "断" and a["pair"] == b["pair"] == "14"
    assert all(hard(e["day"]) and e["day"][1] == "戌" for e in (a, b)) and a["label"] != b["label"]
    assert list(counts.values()) == [[6, 5, 3], [8, 6, 5], [1, 1, 1], [3, 1, 2]]
    for day, j, thief, attack in [("丙戌", 6, "", "124"), ("庚戌", 3, "", "14"), ("壬戌", 12, "3", "2")]:
        assert M["analyze"](day, (1-j) % 12)[2:] == (thief, attack)
    assert scope["丙戌", 6][0] == scope["壬戌", 12][0] == "子"
    contention, wrapped = [], Counter()
    for n, phrase in json.loads(Z["DATA"].read_bytes())["observation"]["contrasts"]:
        d, j, u = Z["position"]((n-5)//7)
        if "争" in phrase:
            assert (d, j) in scope
            yang = sum(M["B"].index(b) % 2 == 0 for b in set(u))
            assert yang == (2 if phrase[1] == "阳" else 1)
            contention.append([n, d, j, u, phrase, yang])
        elif "包" in phrase:
            wrapped[str(len(set(u)))] += 1
    assert len(contention) == 4 and wrapped == {"1": 1, "2": 7, "3": 9, "4": 34}
    return dict(contention=contention, wrapped=wrapped, frequency=freq, examples=examples, orders_by_14_23=signatures, split_fits=len(fits),
                checks=checks, comparison_total_fixed_split=counts, events=events)


if __name__ == "__main__":
    result = replay()
    assert result == json.loads(DATA.read_bytes())
    print("PASS 4 examples + 2 checks / 24 fixed / 36 of 576 split / 18 textual occurrences")
