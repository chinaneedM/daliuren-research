"""Recheck the D6 return/no-ke set and separate same-lodge special handling.
This is a finite structural audit, not a claim of divinatory efficacy."""
from itertools import product
from pathlib import Path
from hashlib import sha1

G = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
LODGES = (2, 4, 5, 7, 5, 7, 8, 10, 11, 1)
STEM_E = (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)
BRANCH_E = (4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4)

def overcomes(a, b):
    return (b - a) % 5 == 2

rows = []
for i in range(60):
    g, b = i % 10, i % 12
    day = G[g] + B[b]
    lodge = LODGES[g]
    D = 6
    H = lambda x: (x + D) % 12
    upper = (H(lodge), lodge, H(b), b)
    lower = (g, upper[0], b, upper[2])
    down, up = [], []
    for j, (lo, hi) in enumerate(zip(lower, upper)):
        lower_element = STEM_E[lo] if j == 0 else BRANCH_E[lo]
        upper_element = BRANCH_E[hi]
        if overcomes(lower_element, upper_element):
            down.append(j + 1)
        if overcomes(upper_element, lower_element):
            up.append(j + 1)
    remote = [
        B[x] for x in upper[1:]
        if overcomes(STEM_E[g], BRANCH_E[x])
        or overcomes(BRANCH_E[x], STEM_E[g])
    ]
    rows.append({
        "day": day,
        "lodge": B[lodge],
        "upper": "".join(B[x] for x in upper),
        "down": down,
        "up": up,
        "remote": remote,
        "same_lodge": lodge == b,
        "well_first": B[H(5)] if b == 1 else B[H(11)] if b == 7 else None,
        "well_middle": B[H(b)],
        "well_end": B[H(lodge)],
        "bazhuan_first": B[(upper[3] - 2) % 12] if lodge == b else None,
        "bazhuan_middle_end": B[H(lodge)] * 2 if lodge == b else None,
    })

no_direct = [r for r in rows if not r["down"] and not r["up"]]
no_remote = [r for r in no_direct if not r["remote"]]
six = {r["day"] for r in no_remote}
four = {r["day"] for r in no_remote if not r["same_lodge"]}
same_lodge = {r["day"] for r in no_remote if r["same_lodge"]}
expected_six = {"丁未", "己未", "辛未", "丁丑", "己丑", "辛丑"}
expected_four = {"己丑", "丁丑", "辛丑", "辛未"}
expected_same = {"丁未", "己未"}

assert len(rows) == 60
assert len(no_direct) == 6 and len(no_remote) == 6
assert six == expected_six
assert four == expected_four
assert same_lodge == expected_same
assert len([r for r in rows if r["down"] or r["up"]]) == 54
assert {r["day"] for r in no_remote if r["same_lodge"]} == six - four
assert all(not r["remote"] for r in no_remote)

well = {r["day"]: r["well_first"] + r["well_middle"] + r["well_end"]
        for r in no_remote}
assert well == {
    "辛未": "巳丑辰",
    "丁丑": "亥未丑",
    "己丑": "亥未丑",
    "辛丑": "亥未辰",
    "丁未": "巳丑丑",
    "己未": "巳丑丑",
}
bazhuan = {r["day"]: r["bazhuan_first"] + r["bazhuan_middle_end"]
           for r in no_remote if r["same_lodge"]}
assert bazhuan == {"丁未": "巳丑丑", "己未": "巳丑丑"}
print("PASS: D6 total=60, direct no-ke=6, no ordinary remote=6, four non-same-lodge + two same-lodge")
print("井栏候选:", well)
print("同宫八专条件式:", bazhuan)
print("D6 direct-ke remainder:", 54)
