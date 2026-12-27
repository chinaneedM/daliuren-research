"""Z = Gugong 417. Test what 'middle on the day' can mean against the plate itself."""
from itertools import permutations, product
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/zhizhi-middle-seat-2819-r1.json"
S = runpy.run_path(str(HERE / "xianjian-order-2813-r1.py"))
A = runpy.run_path(str(HERE / "munong-scan-crosswalk-2816-r1.py"))
F, M, B, G = A["F"], A["M"], A["B"], A["G"]
WIT = {
    "Z6": 3783, "Z13": 6289, "Z65": 6290, "Z91": 6291, "Z92": 6292,
    "Z193": 6293, "Z210": 6294, "Z271": 6295, "Z272": 6296, "Z373": 6297,
}
# Lessons read from right to left. Each pair is upper then lower.
READ = [
    ("戊辰6", 91, "下", "子戊未子亥辰午亥", "子未寅"),
    ("戊辰7", 92, "上", "亥戊巳亥戌辰辰戌", "亥巳亥"),
    ("戊戌6", 271, "下", "子戊未子巳戌子巳", "子未寅"),
    ("戊戌7", 272, "上", "亥戊巳亥辰戌戌辰", "巳亥巳"),
    ("乙酉6", 193, "下", "亥乙午亥辰酉亥辰", "亥午丑"),
    ("乙卯6", 373, "下", "亥乙午亥戌卯巳戌", "午丑申"),
    ("戊子4", 210, "下", "寅戊亥寅酉子午酉", "寅亥申"),
]


def address(k):
    day, ju = k[:2], int(k[2:])
    i, = [j for j in range(60) if G[j % 10] + B[j % 12] == day]
    assert 1 <= ju <= 12
    return [65 + i*6 + (ju-1)//2, "上" if ju % 2 else "下"]


def test_chain(day, d, first):
    t = M["chain"](first, d)
    seats = "".join(M["shift"](x, -d) for x in t)
    void = "".join(x for x in B if x not in A["xun"](day))
    states = "".join("本" if x in void else "临" if g in void else "实"
                     for x, g in zip(t, seats, strict=True))
    return dict(seq=t, ground=seats, void=void, states=states,
                middle_equals_home=t[1] == M["HOME"][day[0]],
                middle_sits_on_home=seats[1] == M["HOME"][day[0]])


def replay():
    s = S["replay"]()
    assert s == json.loads(S["DATA"].read_bytes())
    ncl = {r["day"]: r for r in json.loads((DATA.parent / "wu-returning-2808-r1.json").read_bytes())["rows"]}
    blue = {r["key"]: r["seq"] for r in json.loads((DATA.parent / "wu-titles-and-generals-2815-r1.json").read_bytes())["blue"]}
    assert address("甲子1") == [65, "上"] and address("甲子2") == [65, "下"]
    rows = {}
    for key, n, half, raw, t in READ:
        assert address(key) == [n, half]
        d = (1-int(key[2:])) % 12
        q = F["choose"](key[:2], d)
        assert (raw[::2], raw[1::2]) == (q["upper"], q["lower"]), key
        choices = {x: test_chain(key[:2], d, x) for x in dict.fromkeys(q["raw"])}
        assert t[0] in q["by_rank"] and t == choices[t[0]]["seq"]
        rows[key] = dict(site=[n, half], witness=WIT["Z"+str(n)], raw=raw, Z=t,
                         blue=blue.get(key), choices=choices, calculation=q)
    for k in ("戊辰7", "戊戌7"):
        r = rows[k]
        x = r["Z"][0]
        c = r["choices"][x]
        assert r["Z"] == ncl[k[:2]]["chart"] and r["blue"] == "巳亥巳"
        assert c["states"] == "本临本" and r["calculation"]["by_rank"] == "亥巳"
        assert c["middle_sits_on_home"] == (k == "戊戌7")
        assert c["middle_equals_home"] == (k == "戊辰7")
    readings = rows["戊戌7"]["choices"]
    assert readings["亥"]["middle_equals_home"] and readings["亥"]["ground"] == "巳亥巳"
    assert readings["巳"]["middle_sits_on_home"] and readings["巳"]["ground"] == "亥巳亥"
    assert rows["乙酉6"]["choices"]["亥"]["states"] == "实本临"
    assert rows["乙卯6"]["choices"]["午"]["states"] == "实本临"
    assert rows["戊辰6"]["calculation"]["by_rank"] == "子午"
    assert rows["戊戌6"]["calculation"]["raw"] == "子"
    wu = rows["戊子4"]
    assert wu["calculation"]["eligible"] == "寅午"
    assert wu["choices"]["午"]["states"][0] == "本" and wu["Z"][0] == "寅"
    keys = S["CORE"]
    targets = "".join(rows[k]["Z"][0] for k in keys)
    policies = {}
    for apply_side in (False, True):
        args = []
        for k in keys:
            q = rows[k]["calculation"]
            pool = S["side"](q, q["by_rank"]) if apply_side else q["by_rank"]
            args.append((k, q, pool))
        fixed = ["".join(str(i) for i in order) for order in permutations(range(1, 5))
                 if "".join(next(q["upper"][i-1] for i in order if q["upper"][i-1] in pool)
                            for k, q, pool in args) == targets]
        rings = []
        for ground, start, step in product((False, True), B, (1, -1)):
            if "".join(S["cyclic"](q, pool, ground, start, step) for k, q, pool in args) == targets:
                rings.append([ground, start, step])
        assert not fixed and not rings
        # Control: a changing origin can interpolate both charts. It is not a textual reading.
        day_start = "".join(S["cyclic"](q, pool, True, k[1], 1) for k, q, pool in args)
        assert day_start == targets
        policies["side_first" if apply_side else "all"] = dict(fixed=fixed, rings=rings,
                                                               ground_from_day=day_start)
    return dict(witnesses=WIT, affected_prior_inferences=[2594, 3767, 3775],
                old_inferred="亥巳亥", Z272_read="巳亥巳", policies=policies, rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS Z417 7 diagrams / 3 prior inferences / 2 x (24 orders + 48 fixed starts)")
