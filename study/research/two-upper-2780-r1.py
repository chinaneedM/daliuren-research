"""Read-only audit of the first/fourth overlap subset with two upper attacks."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / "data"
G = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
HOME = dict(zip(G, "寅辰巳未巳未申戌亥丑", strict=True))
ELEM = dict(zip(G + B, "木木火火土土金金水水水土木木土火火土金金土水", strict=True))
OVER = dict(zip("木火土金水", "土金水木火", strict=True))
NOBLE = dict(zip(G, "丑未 子申 亥酉 亥酉 丑未 子申 丑未 午寅 巳卯 巳卯".split(), strict=True))


def shift(x, d):
    return B[(B.index(x)+d) % 12]


def generals(g, d, x):
    def at(n):
        sign = 1 if shift(n, -d) in "亥子丑寅卯辰" else -1
        return "贵蛇朱合勾青空虎常玄阴后"[sign*(B.index(x)-B.index(n)) % 12]
    return "".join(at(n) for n in NOBLE[g])


def path(x, d):
    # Count resident branches and stems overcome on the way back to x.
    spots = [shift(x, j) for j in range(-d, 0)]
    return ["".join(y for y in spot+G if HOME.get(y, y) == spot
                    and OVER[ELEM[x]] == ELEM[y]) for spot in spots]


def analyze(day, d):
    stem, branch = day
    under = stem + shift(HOME[stem], d) + branch + shift(branch, d)
    over = "".join(shift(HOME.get(x, x), d) for x in under)
    thief, attack = [], []
    for i, (a, b) in enumerate(zip(over, under, strict=True), 1):
        if OVER[ELEM[b]] == ELEM[a]:
            thief.append(str(i))
        if OVER[ELEM[a]] == ELEM[b]:
            attack.append(str(i))
    return over, under, "".join(thief), "".join(attack)


def chain(x, d):
    return x + shift(x, d) + shift(x, 2*d)


def main():
    data = json.loads((ROOT / "two-upper-2780-r1.json").read_bytes())
    base = (ROOT / "first-fourth-2779-r1.json").read_bytes()
    assert sha256(base).hexdigest() == data["selection_sha256"]
    src = {(x["day"], x["d"]): x for x in json.loads(base)["rows"]}
    scans = {(x["day"], (1-x["ju"]) % 12): x for x in data["rows"]}
    assert len(src) == 60 and len(scans) == len(data["rows"]) == 7
    found, diff, gen_diff = set(), set(), {}
    counts = Counter()
    for i in range(60):
        day = G[i % 10] + B[i % 12]
        for d in range(12):
            u, l, thief, attacks = analyze(day, d)
            if u[0] != u[3] or thief or not attacks:
                continue
            key = day, d
            row = src[key]
            assert row["upper_attack"] == attacks and not row["thief"]
            candidates = "".join(dict.fromkeys(u[int(n)-1] for n in attacks))
            counts[len(candidates)] += 1
            if len(candidates) != 2:
                continue
            found.add(key)
            x = scans[key]
            assert u == x["upper"] and l == x["lower"]
            first, seat = x["pair"]
            assert shift(seat, d) == first and first in candidates
            assert chain(first, d) == x["diagram"] == row["table"]
            if x["diagram"] != row["model_2524"]:
                diff.add(key)
            marks = generals(day[0], d, first)
            if marks != x["generals"]:
                gen_diff[key] = marks
            match = "".join(q for q in candidates if B.index(q) % 2 == i % 2)
            assert first in match
            counts[(len(match), x["heading"])] += 1
    assert found == scans.keys()
    assert diff == {("甲辰", 10)}
    print("20 upper cases", dict(counts), "general mismatches", gen_diff)
    assert counts == {1: 13, 2: 7, (1, "比用"): 3, (2, "元首"): 1, (2, "涉害"): 3}
    assert not gen_diff
    assert "".join(path("未", 8)) == "亥壬子癸"
    assert "".join(path("卯", 8)) == "未己戌丑"
    assert ["".join(path(x, 10)) for x in "戌寅"] == ["子癸", "辰戊未己戌丑"]
    assert {chain(x, 8) for x in "未卯"} == {"未卯亥", "卯亥未"}
    assert {generals("丁", 8, x)[0] for x in "未卯亥"} == set("常勾贵")
    print("PASS. Dinghai two rotations, Jiachen depth 2:6; no automatic choice")


if __name__ == "__main__":
    main()
