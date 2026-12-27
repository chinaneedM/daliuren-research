"""Offline collation of the 61 fixed keys. The diagrams are manual observations."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "data/licheng-61-2777-r1.json").read_bytes())
B, G = "子丑寅卯辰巳午未申酉戌亥", "甲乙丙丁戊己庚辛壬癸"
home = dict(zip(G, "寅辰巳未巳未申戌亥丑", strict=True))


def keyed(rows):
    result = {(r["day"], r["ju"]): r for r in rows}
    assert len(result) == len(rows)
    return result


def shift(x, d):
    return B[(B.index(x) + d) % 12]


def load(path):
    raw = (root / path).read_bytes()
    assert sha256(raw).hexdigest() == data["pins"][path]
    return keyed(json.loads(raw)["rows"])


def expected(day, d):
    g, b = day
    a = shift(home[g], d)
    c = shift(b, d)
    return shift(c, d) + c + shift(a, d) + a + c + b + a + g


bridge = load("data/jingwei-bridge-2776-r1.json")
old = {"2773": load("data/licheng-images-2773-r1.json"),
       "2774": load("data/licheng-fuyin-2774-r1.json")}
panels = keyed(data["rows"])
assert panels.keys() == bridge.keys() and len(panels) == 61
assert len({r["url"] for r in panels.values()}) == 51
assert len({r["witness"] for r in panels.values()}) == 51
counts, lesson = Counter(), Counter()
uncertain, retained, no_read = set(), set(), set()
for key, chart in panels.items():
    day, j = key
    x = bridge[key]
    d = (1-j) % 12
    assert d == x["d"]
    pic, tab, model = chart["diagram"], x["observed"], x["model_2524"]
    assert len(pic) == 3 and set(pic) <= set(B+"?")
    assert chart["panel"][0] in "上中下" and chart["panel"][1] in "左中右"
    assert chart["url"].endswith(f"Volume_{chart['scan']}_(1700-1725).djvu/{chart['page']}")
    if chart["read"] in old:
        r = old[chart["read"]][key]
        assert (pic, chart["url"], chart["panel"]) == (r.get("chart", r.get("diagram")), r["url"], r["panel"])
    else:
        assert chart["read"] == "2777"
    if "text_pair" in chart:
        u, seat = chart["text_pair"]
        if seat == "?":
            assert key == ("己卯", 1)
        else:
            assert shift(seat, d) == u
        assert pic[0] in (u, "?")
    if "?" in pic:
        uncertain.add(key)
        label = "partial"
    else:
        label = ("both" if pic == tab == model else "table" if pic == tab else
                 "model" if pic == model else "neither")
    counts[x["group"] or "other", label] += 1
    if "U" in x["old"] and pic == tab:
        retained.add(key)
    if not x["lesson_diffs"]:
        assert chart["top"] is None and chart["bottom"] is None
        continue
    t, b = chart["top"], chart["bottom"]
    assert len(t) == len(b) == 4
    exp = expected(day, d)
    for pos, symbol in enumerate(t+b):
        assert symbol in ("?", exp[pos]), (key, pos, symbol, exp[pos])
    for item in x["lesson_diffs"]:
        side, number, source, slash, target = item
        pos = "上下".index(side)*4 + int(number)-1
        assert exp[pos] == target != source and slash == "/"
        value = (t+b)[pos]
        if value == "?":
            no_read.add((day, j, item[:2]))
        lesson["unread" if value == "?" else "matches geometry"] += 1

assert counts == {("crosswalk", "table"): 22, ("crosswalk", "model"): 2,
                  ("residual", "table"): 3, ("residual", "model"): 6,
                  ("other", "both"): 25, ("other", "neither"): 1, ("other", "partial"): 2}
assert uncertain == {("己丑", 2), ("丙辰", 2)}
assert no_read == {("乙丑", 3, "上3"), ("己丑", 2, "下4"), ("庚寅", 5, "下1")}
assert lesson == {"matches geometry": 28, "unread": 3}
assert len(retained) == 6 and ("乙卯", 6) not in retained
assert panels["乙卯", 6]["diagram"] == "午丑申"
assert all(panels[x, 1]["diagram"] == "卯子午" for x in ("丁卯", "己卯", "辛卯"))
assert old["2773"]["庚午", 5]["chart"] == "戌??" and panels["庚午", 5]["diagram"] == "戌午寅"
assert panels["乙丑", 3]["diagram"] == "亥酉酉"
assert bridge["乙丑", 3]["observed"] == "亥酉未"
print("PASS 61 keys on 51 pages. Transmissions", dict(counts))
print("31 target positions", dict(lesson), "old U with same reading", len(retained))
