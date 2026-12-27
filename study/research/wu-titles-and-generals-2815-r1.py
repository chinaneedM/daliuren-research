"""Witness-level test: changing one general is not a change of initial transmission."""
from pathlib import Path
import runpy
import json

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/wu-titles-and-generals-2815-r1.json"
F = runpy.run_path(str(HERE / "jingwei-forks-2809-r1.py"))
M = F["M"]
WIT = {"B97":6193,"B98":6194,"B99":6195,"B100":6196,"L77":5862,"L78":6197,"L79":6198,"L18":6199,"L19":6200,"N1-209":6201,"N1-210":6202,"N1-211":6203,"N1-212":6204}
RING = "贵蛇朱合勾青空虎常玄阴后"
# Readings in order of transmission. Pair notation is right then left.
BLUE = [
    ("戊辰6", "B97", "见机", "134", "子未寅", "蛇青玄贵后虎"),
    ("戊戌6", "L77", "重审", "1", "子未寅", "蛇青空贵后虎"),
    ("戊辰7", "B99", "无依", "12", "巳亥巳", "常阴朱勾常阴"),
    ("戊戌7", "L78", "无依", "12", "巳亥巳", "常阴朱勾常阴"),
    ("甲午11", "L18", "见机", "13", "辰午申", "合合青蛇虎后"),
]


def ring(phase, sign, x):
    return RING[(phase + sign * M["B"].index(x)) % 12]


def forced_by_ends(cols):
    # No assumption about which branch carries the Noble or which direction is used.
    options = []
    for phase in range(12):
        for sign in [1, -1]:
            if all(ring(phase, sign, x) == y for x, y in zip("子寅", cols[::2], strict=True)):
                options.append(dict(zero=phase, step=sign, middle=ring(phase, sign, "未")))
    return options


def replay():
    wu = json.loads((DATA.parent / "wu-returning-2808-r1.json").read_bytes())
    old = {v["day"]: v for v in wu["rows"]}
    rows, mismatches = [], []
    for k, page, title, thief, seq, marks in BLUE:
        day, d = k[:2], (1-int(k[2:])) % 12
        q = F["choose"](day, d)
        assert q["thief"] == thief and seq[0] in q["eligible"]
        assert seq == M["chain"](seq[0], d)
        expected = "".join(M["generals"](day[0], d, x) for x in seq)
        for i, (a, b) in enumerate(zip(marks, expected, strict=True)):
            if a != b:
                mismatches.append([k, i//2+1, "右左"[i % 2], a, b])
        if d == 6:
            assert old[day]["matching_the_gloss"] == [seq]
            assert (old[day]["chart"] == seq) == (day == "戊戌")
        rows.append(dict(key=k, page=WIT[page], heading=title, upper=q["upper"], lower=q["lower"],
                         thief=thief, attack=q["attack"], eligible=q["eligible"], seq=seq,
                         raw_pairs=marks, calculated=expected))
    assert mismatches == [["戊辰6", 2, "右", "玄", "空"]]
    assert [r["eligible"] for r in rows] == ["子午", "子", "亥巳", "亥巳", "辰申"]
    taipei = dict(witness=WIT["N1-209"], upper="子未亥午", lower="戊子辰亥",
                  heading="见机", seq="子未寅", raw_pairs="蛇青空贵后虎")
    assert all(taipei[k] == rows[0][k] for k in ["upper", "lower", "heading", "seq"])
    assert taipei["raw_pairs"] == rows[0]["calculated"] == rows[1]["raw_pairs"]
    options = [forced_by_ends(rows[0]["raw_pairs"][i::2]) for i in range(2)]
    assert all(len(v) == 1 for v in options)
    assert [v[0]["middle"] for v in options] == ["空", "贵"]
    assert [x for x in M["B"] if M["generals"]("戊", 7, x)[0] == "玄"] == ["辰"]
    # Chen hour is the title reading. Infer the general, do not insert it in the source.
    example = dict(witness="DLR-WIT-0919", day="戊辰", hour="辰", chart="巳亥巳",
                   pairs_day="常朱常", inferred_general=M["shift"]("辰", 6))
    assert example["chart"] == rows[2]["seq"] and example["pairs_day"] == rows[2]["calculated"][::2]
    assert M["shift"]("巳", -6) == "亥" and example["inferred_general"] == "戌"
    return dict(witnesses=WIT, blue=rows, taipei=taipei, mismatches=mismatches,
                from_endpoints=options, guide=example)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 5 blue charts / 30 general positions / 1 discrepancy / 24 rotations per side")
