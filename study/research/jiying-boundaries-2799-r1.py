"""Locate jumps between verified plates, without imputing the intervening leaves."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jiying-boundaries-2799-r1.json"
Z = runpy.run_path(str(HERE / "zhizhi-bubei-2790-r1.py"))
# PDF, scan, witness, day and day-stem upper (normalized), optional branch upper.
# Endpoints of intervals only. The first and last scans of the set aren't required.
CUTS = [
    ((1, 126, 5954, "己巳", "申午"), (2, 2, 5956, "庚午", "申")),
    ((2, 124, 5957, "乙亥", "巳子"), (3, 2, 5958, "丙子", "巳")),
    ((3, 62, 5874, "戊寅", "丑戌"), (7, 3, 5921, "戊寅", "子酉")),
    ((7, 71, 5835, "辛巳", "亥午"), (4, 2, 5877, "壬午", "亥")),
    ((4, 118, 5959, "丁亥", "申子"), (4, 122, 5963, "戊子", "子未")),
    ((4, 178, 5964, "辛卯", "午亥"), (5, 2, 5965, "辛卯", "巳戌")),
    ((5, 52, 5966, "癸巳", "寅午"), (6, 2, 5967, "甲午", "寅")),
    ((6, 99, 5968, "己亥", "申子"), (8, 3, 5842, "丙午", "申酉")),
    ((8, 120, 5971, "辛亥", "亥子"), (9, 2, 5972, "壬子", "亥子")),
    ((9, 116, 5973, "丁巳", "申午"), (10, 2, 5974, "戊午", "巳"))]


def replay():
    order = [Z["position"](n) for n in range(720)]

    def endpoint(vol, p, w, day, seen):
        idx, = [i for i, (d, j, u) in enumerate(order)
                if d == day and u[::2].startswith(seen)]
        return dict(pdf=vol, page=p, witness=f"DLR-WIT-{w}", day=day,
                    stem_or_both=seen, ju=order[idx][1], ordinal=idx+1)

    def key(n):
        d, j, _ = order[n-1]
        return d + str(j)

    bounds, slots, seq = [], [], []
    for left, right in CUTS:
        a, b = endpoint(*left), endpoint(*right)
        if not seq:
            seq.append(a["pdf"])
        assert seq[-1] == a["pdf"]
        if seq[-1] != b["pdf"]:
            seq.append(b["pdf"])
        assert a["ordinal"] < b["ordinal"]
        gap = [key(k) for k in range(a["ordinal"]+1, b["ordinal"])]
        slots.extend(gap)
        bounds.append(dict(left=a, right=b, intervening_diagram_slots=gap))
    assert sorted(seq) == list(range(1, 11))
    reported = [d+str(j) for d, count in zip(
        "戊子 庚子 辛丑 壬寅 癸卯 甲辰 乙巳 丙午".split(), [5]+[12]*6+[9], strict=True)
                for j in range(1, count+1)]
    assert slots == reported and len(set(slots)) == 86
    assert key(451) == "辛丑7" and slots[23] == key(451)
    earlier = endpoint(6, 100, 5969, "己亥", "酉丑")
    assert earlier["ordinal"] + 1 == bounds[7]["left"]["ordinal"]
    assert bounds[7]["intervening_diagram_slots"][-1] == "丙午9"
    day, j, u = order[bounds[7]["right"]["ordinal"]-2]
    assert (day, j, u) == ("丙午", 9, "酉丑戌寅")
    return dict(content_order=seq, boundaries=bounds, reversed_tail=earlier,
                compared_to="DLR-WIT-5522", interval_total=len(slots),
                gloss_only=dict(witness="DLR-WIT-5841", hypothesis="丙午9", plate_seen=False))


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 10 boundaries / 5 + 81 diagram slots / reversed pair / no global census")
