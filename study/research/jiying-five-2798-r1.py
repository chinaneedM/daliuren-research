"""Keep the manuscript general pairs separate from Licheng's final verbal glosses."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jiying-five-2798-r1.json"
P = runpy.run_path(str(HERE / "returning-six-2796-r1.py"))
M = P["M"]
# Read adjacent glosses from the right, then left. "同" and empty remain different.
IMAGES = [
    ("辛未", 5942, "巳丑辰", ["后玄", "虎蛇", "阴阴"]),
    ("丁丑", 5944, "亥未丑", ["贵朱", "勾阴", "阴勾"]),
    ("己丑", 5946, "亥未丑", ["蛇合", "青后", "后青"]),
    ("丁未", 5948, "巳丑丑", ["空常", "阴勾", "同"]),
    ("己未", 5950, "巳丑丑", ["虎玄", "后青", None])]


def replay():
    previous = {r["day"]: r for r in P["replay"]()["rows"]}
    observed, count = [], 0
    for day, w, x, pairs in IMAGES:
        base = previous.pop(day)
        assert base["calculated"] == x
        calc = [M["generals"](day[0], 6, b) for b in x]
        for i, p in enumerate(pairs):
            if p == "同":
                assert i == 2 and calc[i] == calc[i-1] and x[i] == x[i-1]
            elif p is not None:
                assert calc[i] == p
                count += 1
        assert calc[0] == base["normalized"]
        observed.append(dict(day=day, chart=f"DLR-WIT-{w}", continuation=f"DLR-WIT-{w+1}",
                             triple=x, chart_pairs=pairs, calculated=calc))
    assert list(previous) == ["辛丑"] and count == 13
    controls = []
    for day, wit, x in [("辛卯", 5953, "卯酉卯"), ("戊寅", 5922, "寅申寅"), ("己卯", 5934, "卯酉卯")]:
        u, l, t, a = M["analyze"](day, 6)
        assert t and x[0] in [u[int(i)-1] for i in t] and M["chain"](x[0], 6) == x
        controls.append(dict(day=day, chart=f"DLR-WIT-{wit}", triple=x, thief=t, attack=a))
    assert controls[0]["thief"] == "4" and controls[0]["attack"] == "3"
    refs = []
    for j, x, printed, side in [(9, "亥卯未", "青合", 0), (4, "亥未未", "虎合", 1)]:
        d = (1-j) % 12
        assert x == P["W"]["witnessed"]()["辛未", d]["observed_trans"]
        pairs = [M["generals"]("辛", d, b) for b in x]
        assert pairs[0] == printed
        needed = previous["辛丑"]["normalized"][side]
        indices = [i+1 for i, pair in enumerate(pairs) if pair[side] == needed]
        assert indices == ([3] if j == 9 else [2, 3])
        refs.append(dict(day="辛未", ju=j, triple=x, pairs=pairs, caption_pair=printed,
                         from_xinchou=["昼", "夜"][side], required=needed, positions=indices))
    return dict(charts=observed, explicit_pairs=count, control_wuyi=controls, references=refs)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 5 Wuyi diagrams / 13 explicit pairs + one ditto + one blank / 3 controls / 2 links")
