"""Infer each orientation independently from the printed ring and one running gloss."""
from itertools import product
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/xin-eleven-2803-r1.json"
P = runpy.run_path(str(HERE / "returning-six-2796-r1.py"))
M, B = P["M"], P["B"]
ORDER = "贵蛇朱合勾青空虎常玄阴后"
D = 2
# Ink on the periphery and in the clause. The small names within the triple
# are withheld from the fit. A repeated digital transcription is not a second vote.
READ = [
    ("辛未", 5917, 481, 67, 734, 647, "寅辰午", "寅子", "常乙", "六酉白"),
    ("辛巳", 5881, 481, 95, 736, 611, "寅辰午", "寅子", "常乙", "六酉白"),
    ("辛卯", 5741, 481, 123, 738, 614, "巳未酉", "巳卯", "后武", "六酉青"),
    ("辛丑", 5781, 482, 23, 740, 627, "卯巳未", "卯丑", "武蛇", "六酉白"),
    ("辛亥", 5995, 482, 51, 742, 597, "丑卯巳", "丑亥", "白后", "六酉白"),
    ("辛酉", 5996, 482, 79, 744, 631, "丑卯巳", "丑亥", "白后", "六酉白")]
NORM = str.maketrans("乙武白六", "贵玄虎合")


def name(b, g, sign):
    return ORDER[sign * (B.index(b) - B.index(g)) % 12]


def fit(points):
    return [g + ("顺" if sign == 1 else "逆") for g, sign in product(B, [1, -1])
            if all(name(b, g, sign) == t for b, t in points)]


def replay():
    table = P["W"]["witnessed"]()
    lc = json.loads((DATA.parent / "licheng-overlays-2795-r1.json").read_bytes())
    rows = []
    for day, w, v, p, vol, ln, x, xy, pair, edge in READ:
        u, l, t, a = M["analyze"](day, D)
        assert u[:2] == "子寅" and t == "" and edge[1] == "酉"
        assert x == table[day, D]["observed_trans"] == M["chain"](xy[0], D)
        assert M["shift"](xy[1], D) == x[0]
        assert any(s.startswith("35:") and s.endswith(":" + xy) for s in lc["hits"][str(vol)])
        fixed = [M["generals"]("辛", D, b) for b in x]
        first = pair.translate(NORM)
        vertex = edge[::2].translate(NORM)
        # The common rule, inferred afterwards, is not used to limit the 24 candidates.
        fits = [fit([(x[0], first[i]), ("酉", vertex[i])]) for i in range(2)]
        assert "午顺" in fits[0] and fixed[0][0] == first[0]
        assert all(name(b, "午", 1) + name(b, "寅", 1) == M["generals"]("辛", D, b) for b in B)
        assert fits[1] == {"辛卯": ["寅逆"], "辛丑": ["寅顺", "辰逆"]}.get(day, ["寅顺"])
        rows.append(dict(day=day, source=f"DLR-WIT-{w}", image=[v, p], header=[vol, ln],
                         triple=x, phrase=xy, clause=pair, edge=edge, upper=u, lower=l,
                         direct_attacks=a, regular=fixed, unrestricted_day=fits[0],
                         unrestricted_night=fits[1], initial_alone=fit([(x[0], first[1])])))
    assert len(rows) == len({r["day"] for r in rows}) == 6
    assert set.intersection(*(set(r["unrestricted_day"]) for r in rows)) == {"午顺"}
    assert set.intersection(*(set(r["unrestricted_night"]) for r in rows if r["day"] != "辛卯")) == {"寅顺"}
    assert not set.intersection(*(set(r["unrestricted_night"]) for r in rows))
    assert set(rows[2]["initial_alone"]) == {"寅逆", "申顺"}
    assert (M["shift"]("午", -D), M["shift"]("寅", -D)) == ("辰", "子")
    assert fit([("巳", "玄"), ("酉", "虎")]) == []  # changing the rim alone is insufficient
    assert fit([("巳", "合"), ("酉", "青")]) == []
    reverse = [name(b, "寅", -1) for b in rows[2]["triple"]]
    assert reverse == ["玄", "虎", "青"]
    return dict(rows=rows, d=D, seats="辰子", xinmao_night_reverse_predictions=reverse,
                order=ORDER, initial_and_you_only=True)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 6 Xin plates / 24 candidates per side / 2 controls on one-point repairs")
