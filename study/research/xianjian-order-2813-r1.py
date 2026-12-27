"""Separate the side constraint from order within it. No production tie-break."""
from itertools import permutations
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/xianjian-order-2813-r1.json"
P = runpy.run_path(str(HERE / "jingwei-parity-2812-r1.py"))
A, F, M = P["A"], P["F"], P["M"]
Z = M["B"]
CORE = ["戊辰6", "戊辰7", "戊戌7"]
CONTROL = ["甲午11", "甲辰11"]


def positions(q, x):
    return q["choices"][x]["positions"]


def side(q, pool):
    # All three tied keys are yang days. No fallback is inferred for other keys.
    return "".join(x for x in pool if any(i <= 2 for i in positions(q, x)))


def cyclic(q, pool, ground, start, step):
    def offset(x):
        b = q["choices"][x]["ground"] if ground else x
        return (step * (Z.index(b)-Z.index(start))) % 12
    return min(pool, key=offset)


def matches(keys, d, pick):
    return "".join(pick(d[k]) for k in keys) == "".join(d[k]["G"][0] for k in keys)


def replay():
    src = P["replay"]()
    assert src == json.loads(P["DATA"].read_bytes())
    full = {r["key"]: r for r in src["rows"]}
    rows = json.loads(A["DATA"].read_bytes())["rows"]
    d = {r["key"]: dict(r, q=F["choose"](r["key"][:2], (1-int(r["key"][2:])) % 12)) for r in rows}
    assert [k for k, v in d.items() if len(v["rank"]) > 1] == CORE
    old = json.loads((HERE.parent / "SESSION-2524-JINGWEI-XIANJIAN-SEMANTIC-TIE-AUDIT-R1.json").read_bytes())
    history = {r["day"]+str(1+(-r["d"]) % 12): r for r in old["rows"]}
    assert list(history) == CORE
    details = []
    for k in CORE + CONTROL:
        r, q = d[k], d[k]["q"]
        day, shift = k[:2], (1-int(k[2:])) % 12
        assert q["thief"] and M["G"].index(day[0]) % 2 == 0
        assert r["J"] == r["G"] and len(q["eligible"]) == 2
        tracks = {}
        for x in q["eligible"]:
            a = q["choices"][x]
            marks = a["marks"]
            assert F["harm"](x, shift, True) == (marks, a["depth"])
            steps = [(Z.index(t[0])-Z.index(a["ground"])) % 12 for t in marks]
            assert all(0 <= i < shift for i in steps)
            variants = {str(int(skip))+str(int(end)): F["harm"](x, shift, True, skip, end)[1]
                        for skip in [False, True] for end in [False, True]}
            tracks[a["ground"]] = dict(branch=x, positions=a["positions"], hits=marks, steps=steps,
                                         counts=variants)
        if k in CORE:
            h = history[k]
            assert q["eligible"] == q["by_depth"] == q["by_rank"]
            picked = side(q, q["eligible"])
            assert picked == "".join(x["u"] for x in h["eligible"])
            assert h["observed"] == r["G"]
            assert set(tracks) == {"巳", "亥"} and all(v["counts"]["00"] == 4 for v in tracks.values())
            assert all(cyclic(q, picked, False, t["start"], 1) == t["chosen"]
                       for t in h["cyclic_start_sensitivity"])
        else:
            assert q["by_rank"] == q["by_depth"] == r["G"][0] == "辰"
            assert [tracks[g]["counts"] for g in "寅午"] == [
                {"00": 3, "01": 4, "10": 1, "11": 2}, {"00": 2, "01": 2, "10": 1, "11": 1}]
            picked = None
        details.append(dict(key=k, offset=shift, readings=r["plate_JG"], printed=r["G"],
                            lower=q["lower"], upper=q["upper"], thief=q["thief"], after_parity=q["eligible"],
                            rank=q["by_rank"], gan_side_if_tied=picked, tracks=tracks))
    for g in "巳亥":
        assert len({(tuple(v["tracks"][g]["hits"]), tuple(v["tracks"][g]["steps"]))
                    for v in details[:3]}) == 1
    results = {}
    for restrict in (False, True):
        def get_pool(q):
            return side(q, q["eligible"]) if restrict else q["eligible"]
        hit = {}
        for ground in (False, True):
            for step, direction in [(1, "+"), (-1, "-")]:
                key = ("earth" if ground else "sky")+direction
                hit[key] = "".join(b for b in Z if matches(CORE, d, lambda r:
                    cyclic(r["q"], get_pool(r["q"]), ground, b, step)))
        def earliest(r, order):
            q = r["q"]
            return min(get_pool(q), key=lambda x: min(order.index(i) for i in positions(q, x)))
        hit["lesson_orders"] = ["".join(map(str, p)) for p in permutations(range(1, 5))
                                if matches(CORE, d, lambda r: earliest(r, p))]
        results["gan_first" if restrict else "unfiltered"] = hit
    un, pre = results["unfiltered"], results["gan_first"]
    assert un["sky+"] == "子" and un["sky-"] == "巳"
    assert un["earth+"] == un["earth-"] == ""
    assert un["lesson_orders"] == ["2134", "2143", "2314", "3214"]
    assert pre["sky+"] == "".join(old["metrics"]["common_matching_cyclic_starts"]) == "子丑寅卯辰巳"
    assert len(pre["lesson_orders"]) == 12
    wu = [r for r in full.values() if {"巳", "亥"} <= set(r["ground"].values())]
    assert {r["key"] for r in wu} == set(CORE + ["戊子7", "戊午7", "戊寅7", "戊申7"])
    all_six = [r for r in wu if r["key"].endswith("7")]
    assert len(all_six) == 6 and all(r["raw"].startswith("亥巳") for r in all_six)
    assert all(r["observed"] == r["eligible"] for r in all_six if r["key"] not in CORE)
    ties = [k for k in d if len(d[k]["depth"]) > 1]
    stress = {}
    for start, step in [("子", 1), ("巳", -1)]:
        stress[start] = {k: cyclic(d[k]["q"], d[k]["depth"], False, start, step) for k in ties}
    assert len(ties) == 15
    assert [sum(x == d[k]["G"][0] for k, x in t.items()) for t in stress.values()] == [5, 6]
    return dict(witnesses={"J23":6120,"J24":6121,"G8":2805,"Y29":6182,"Y30":6183,"Y33":6184}, count_bits="omit_start,include_home",
                five=details, matching_starts_and_orders=results, wu_seven=all_six,
                stress_only_depth_before_rank=stress)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 3 ties + 2 endpoint controls / 6 Wu returns / 2 side policies / 15 depth ties")
