"""The nine non-first Licheng charts outside the literal pattern. No production imports."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/licheng-nine-2801-r1.json"
P = runpy.run_path(str(HERE / "returning-six-2796-r1.py"))
M, B = P["M"], P["B"]
OBS = [
    # day, ju, scan id, volume, line, literal fragment (including non-branches),
    # normalized diagram, normalized clause pair (None when not given)
    ("甲子", 6, 5976, 733, 228, "寅卯未", "寅酉辰", "后虎"),
    ("甲子", 7, 5976, 733, 245, "申寅相加", "寅申寅", "后虎"),
    ("戊寅", 12, 5800, 735, 986, "辰加卯用", "辰巳午", "合合"),
    ("癸未", 12, 5977, 736, 986, None, "申寅申", None),
    ("癸巳", 12, 5978, 738, 973, "蒿矢", "未申酉", None),
    ("庚子", 8, 5780, 740, 420, "己加子", "巳戌卯", "常阴"),
    ("乙巳", 7, 5655, 741, 389, "已加亥", "巳亥巳", "虎玄"),
    ("丁未", 7, 5919, 741, 712, "晝空", "巳丑丑", "空常"),
    ("庚戌", 2, 5821, 742, 333, "干加未", "午巳辰", "青蛇")]


def replay():
    old = json.loads((HERE.parent / "data/licheng-overlays-2795-r1.json").read_bytes())
    outside = [k for k in old["unmatched"] if k[2:] != "1"]
    assert len(old["unmatched"]) == 63 and outside == [d+str(j) for d, j, *_ in OBS]
    assert sum(map(len, old["hits"].values())) == 657
    table = P["W"]["witnessed"]()
    six = {r["day"]: r for r in P["replay"]()["rows"]}
    rows = []
    for day, j, w, vol, line, literal, seen, pair in OBS:
        d = (1-j) % 12
        g = day[0]
        u, l, thieves, attacks = M["analyze"](day, d)
        remote = "".join(x for x in u[1:] if M["OVER"][M["ELEM"][x]] == M["ELEM"][g])
        inverse = "".join(x for x in u[1:] if M["OVER"][M["ELEM"][g]] == M["ELEM"][x])
        depth = {}
        if thieves or attacks:
            pool = "".join(u[int(i)-1] for i in thieves or attacks)
            if len(pool) > 1:
                pool = "".join(x for x in pool if B.index(x) % 2 == M["G"].index(g) % 2)
            if len(pool) > 1:
                assert day == "甲子" and j == 7 and thieves == "23" and pool == "寅午"
                for b in pool:
                    path = [M["shift"](b, k) for k in range(-d, 0)]
                    depth[b] = ["".join(c for c in spot+M["G"] if M["HOME"].get(c, c) == spot
                                        and M["OVER"][M["ELEM"][c]] == M["ELEM"][b])
                                for spot in path]
                assert ["".join(v) for v in depth.values()] == ["申庚酉辛", "子癸"]
                pool = max(pool, key=lambda b: len("".join(depth[b])))
            assert len(pool) == 1
            mode, x = ("下贼" if thieves else "上克"), M["chain"](pool, d)
        elif remote:
            assert len(remote) == 1
            mode, x = "遥克日", M["chain"](remote, d)
        elif day == "癸未":
            assert not inverse and len(set(u)) == 4 and M["G"].index(g) % 2
            mode, x = "阴昴星", M["shift"]("酉", -d) + u[0] + u[2]
        else:
            assert not inverse and day == "丁未" and j == 7
            mode, x = "无克返吟", six[day]["calculated"]
        assert x == seen == table[day, d]["observed_trans"]
        base = M["shift"](x[0], -d)
        if literal and "加" in literal and len(literal) == 3:
            assert literal[0] not in B and literal[2] == base
        if pair:
            assert [b for b in B if M["generals"](g, d, b) == pair] == [x[0]]
        h = P["xun"](day)
        rows.append(dict(day=day, ju=j, witness=f"DLR-WIT-{w}", at=[vol, line],
                         literal=literal, diagram=seen, clause_pair=pair, upper=u, lower=l,
                         thieves=thieves, attacks=attacks, route=mode, depth=depth,
                         remote_if_no_direct=None if thieves or attacks else [remote, inverse],
                         calculated=x, below_initial=base, hidden="".join(h[b] for b in x)))
    assert len({r["witness"] for r in rows}) == 8
    assert "".join(r["below_initial"] for r in rows) == "未申卯未午子亥亥未"
    assert rows[1]["thieves"] == "23" and M["generals"]("甲", 6, "申") == "青蛇"
    assert rows[3]["calculated"][0] == rows[3]["upper"][2] and rows[3]["route"] == "阴昴星"
    assert M["shift"]("未", 1) == "申" == M["shift"]("酉", -1)
    assert rows[4]["remote_if_no_direct"] == ["未", "午"]
    assert rows[8]["hidden"][0] == "丙" and P["xun"]("庚戌")["未"] == "丁"
    controls = []
    for i, wid, day_column in [(0, 5979, "后勾玄"), (1, 5982, "后青后")]:
        r = rows[i]
        trip = r["diagram"]
        assert "".join(M["generals"]("甲", (1-r["ju"]) % 12, b)[0] for b in trip) == day_column
        controls.append(dict(witness=f"DLR-WIT-{wid}", triple=trip, single_names=day_column))
    return dict(strict=657, jiying=controls, unmatched_first=54, checked_nonfirst=rows,
                keep_separate="定式命中、图读、按位复算")


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 657 + 54 + 9 / 8 scans / 7 clause pairs / 2 without pairs / 9 diagram checks")
