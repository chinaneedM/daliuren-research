"""Is fourth-place suppression distinguishable from keeping the original candidates?"""
from collections import Counter
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/seat-removal-2786-r1.json"
m = runpy.run_path(str(HERE / "two-upper-2780-r1.py"))
base = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))
G, B, K, E = (m[k] for k in ("G", "B", "OVER", "ELEM"))


def hypothetical(day, d, u, left):
    if left:
        assert len(left) == 1
        return "direct", m["chain"](left, d)
    g, b = day
    # Only the three cases newly emptied by this experiment enter here.
    remote = [x for x in u[1:3] if K[E[x]] == E[g]]
    if remote:
        assert len(remote) == 1
        return "remote_over_stem", m["chain"](remote[0], d)
    shot = [x for x in u[1:3] if K[E[g]] == E[x]]
    if shot:
        assert len(shot) == 1
        return "stem_over_remote", m["chain"](shot[0], d)
    assert day == "辛酉" and G.index(g) % 2 and len(set(u)) == 3
    return "conditional_bieze", m["shift"](b, 4) + u[0] * 2


def replay():
    source = base["witnessed"]()
    counts = Counter()
    rows = []
    for (day, d), r in source.items():
        u, l, t, a = m["analyze"](day, d)
        assert (u[::-1], l[::-1]) == (r["expected_top"], r["expected_bottom"])
        eq = u[0] == u[3]
        assert eq == (l[3] == m["HOME"][day[0]])
        before = base["candidates"](u, l)
        after = base["candidates"](u, l, 3 if eq else -1)
        assert (t, a) == before[:2]
        old, new = before[2], after[2]
        if not eq:
            assert before == after
            counts["other"] += 1
            continue
        if "4" not in t+a:
            label = "no_fourth_attack"
        elif "4" not in (t or a):
            label = "fourth_lower_priority"
        elif set(old) == set(new):
            assert "1" in (t or a)
            label = "same_branch_remains"
        else:
            label = "reduced" if new else "emptied"
            assert r["lesson_match"] and r["observed_top"] == u[::-1]
            route, value = hypothetical(day, d, u, new)
            assert (value == r["observed_trans"]) == bool(new)
            rows.append(dict(day=day, ju=1+(-d)%12, d=d, upper=u, lower=l,
                             thief=t, attack=a, candidates=old, retained=new,
                             assumed_route=route, conditional=value,
                             table=r["observed_trans"], model_2524=r["prior_model_trans"]))
        if label not in ("reduced", "emptied"):
            assert old == new
        counts[label] += 1
    assert counts == dict(other=660, no_fourth_attack=38, fourth_lower_priority=3,
                          same_branch_remains=11, reduced=5, emptied=3)
    assert {x["day"]: x["conditional"] for x in rows if not x["retained"]} == {
        "戊寅": "亥寅巳", "乙巳": "辰卯寅", "辛酉": "丑亥亥"}
    u, l, t, a = m["analyze"]("辛酉", 11)
    assert not (t or a) and u == "酉申申未" and len(set(u)) == 3
    assert hypothetical("辛酉", 11, u, "")[1] == source["辛酉", 11]["observed_trans"] == "丑酉酉"
    return dict(table_source={"id": "DLR-SRC-0016", "work": "六壬经纬", "layer": "卷二定式网络录表",
                              "url": "https://wap.bjoshop.com/library/detail.asp?id=392364",
                              "field": "observed_trans", "inputs": "SESSION-2524", "audit": "SESSION-2776"},
                counts=dict(counts), changed=sorted(rows, key=lambda x: x["ju"]),
                control=dict(day="辛酉", ju=2, upper=u, lower=l, table="丑酉酉"))


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 720 / 60 overlaps / 19 priority positions / 8 branch changes / 3 conditional fallbacks")
