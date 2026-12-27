"""Keep the order for naming missing roles separate from a destructive counterfactual."""
from collections import Counter
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/lesson-order-2788-r1.json"
m = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))


def load(stem):
    return json.loads((DATA.parent / (stem + "-r1.json")).read_bytes())


def replay():
    web = m["witnessed"]()
    # Never infer a Licheng observation from a Jingwei key or the expected chart.
    pictures = {(x["day"], x["ju"]): x for x in load("licheng-61-2777")["rows"]}
    for file, field in [("seat-removal-2786", "changed"), ("returning-triads-2787", "rows")]:
        record = load(file)
        source = record["table_source"]
        assert (source["id"], source["field"]) == ("DLR-SRC-0016", "observed_trans")
        for x in record[field]:
            assert web[x["day"], x["d"]][source["field"]] == x["table"]
    counts = Counter()
    old, changed, detail, mismatches = set(), set(), [], []
    for (day, d), r in web.items():
        ju = 1 + (-d) % 12
        g, b = day
        h = lambda y: m["h"](y, d)
        first, third = h(m["LODGE"][g]), h(b)
        u = first + h(first) + third + h(third)
        l = g + first + b + third
        if len(set(u)) != 3:
            continue
        assert d not in (0, 6)
        assert (u[0] == u[3]) != (u[1] == u[2])
        assert (u[0] == u[3]) == (third == m["LODGE"][g])
        assert (u[1] == u[2]) == (first == b)
        order = "3412" if m["G"].index(g) % 2 else "1234"
        first_seen, repeats = {}, []
        for number in order:
            x = u[int(number)-1]
            if x in first_seen:
                repeats.append((first_seen[x], number))
            else:
                first_seen[x] = number
        ((keep, omit),) = repeats
        pair = "".join(sorted(keep + omit))
        counts[order + "_" + pair] += 1
        before = m["candidates"](u, l)
        after = m["candidates"](u, l, int(omit)-1)
        if before[:2] != after[:2]:
            counts["raw_positions"] += 1
        if (before[0] or before[1]) != (after[0] or after[1]):
            counts["priority_positions"] += 1
        if pair == "14" and set(m["candidates"](u, l, 3)[2]) != set(before[2]):
            old.add((day, ju))
        diff = set(before[2]) != set(after[2])
        if diff:
            assert pair == "14"
            changed.add((day, ju))
        if (u[::-1], l[::-1]) != (r["observed_top"], r["observed_bottom"]):
            p = pictures[day, ju]
            assert not r["lesson_match"] and (p["top"], p["bottom"]) == (u[::-1], l[::-1])
            mismatches.append(dict(day=day, ju=ju, witness=p["witness"],
                                   jingwei=[r["observed_top"], r["observed_bottom"], r["observed_trans"]],
                                   licheng=[p["top"], p["bottom"], p["diagram"]]))
        if diff or (day, ju) in {("乙卯", 12), ("乙亥", 6), ("乙酉", 6), ("乙巳", 2)}:
            detail.append(dict(day=day, ju=ju, upper=u, lower=l, order=order, keep=keep, omit=omit,
                               before=list(before), after=list(after), set_changed=diff,
                               jingwei=r["observed_trans"]))
    assert counts == {"1234_14": 26, "1234_23": 26, "3412_14": 24, "3412_23": 24,
                      "raw_positions": 38, "priority_positions": 32}
    assert old == {(x["day"], x["ju"]) for x in load("seat-removal-2786")["changed"]}
    assert changed == {("戊寅", 10), ("乙丑", 10), ("丁巳", 11), ("乙未", 4), ("癸酉", 9), ("辛巳", 8)}
    assert old & changed == {("戊寅", 10)} and len(old | changed) == 13
    assert len(mismatches) == 4 and len(detail) == 10
    assert {x["day"]: (x["jingwei"][2], x["licheng"][2]) for x in mismatches} == {
        "乙未": ("丑未未", "丑戌未"), "壬辰": ("酉寅未", "寅未子"),
        "丙辰": ("卯寅丑", "卯寅?"), "戊午": ("卯寅丑", "卯寅丑")}
    return dict(scope=100, counts=dict(counts), columns=["thieves", "upper_attacks", "priority_branches"],
                controls=detail, left_to_right=mismatches)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 100 / 38 raw / 32 priority / 6 sets / intersection 1 / 4 book contrasts")
