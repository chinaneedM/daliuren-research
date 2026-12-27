"""Replay differences within twelve Zhizhi panels plus two two-reading controls."""
from hashlib import sha256
from pathlib import Path
import json

directory = Path(__file__).resolve().parents[1] / "data"
data = json.loads((directory / "zhizhi-12-2778-r1.json").read_bytes())
G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
HOME = dict(zip(G, "寅辰巳未巳未申戌亥丑", strict=True))
NOBLE = dict(zip(G, ["丑未", "子申", "亥酉", "亥酉", "丑未",
                    "子申", "丑未", "午寅", "巳卯", "巳卯"], strict=True))
ELEMENT = dict(zip(G+B, "木木火火土土金金水水水土木木土火火土金金土水", strict=True))
CANON = str.maketrans("騰六元", "蛇合玄")


def load(name):
    raw = (directory / name).read_bytes()
    assert sha256(raw).hexdigest() == data["pins"][name]
    return {(r["day"], r["ju"]): r["diagram"] for r in json.loads(raw)["rows"]}


def shift(x, d):
    return B[(B.index(x)+d) % 12]


def xun(day, branch):
    n = B.index(day[1]) - G.index(day[0])
    return (G + "空空")[(B.index(branch)-n) % 12]


def kin(g, x):
    a, b = ("木火土金水".index(ELEMENT[u]) for u in (g, x))
    return "兄子財官文"[(b-a) % 5]


def pair(g, d, x):
    # Starting from the seat of each noble. Printed columns read night then day.
    def at(n):
        sign = 1 if shift(n, -d) in "亥子丑寅卯辰" else -1
        return "貴蛇朱合勾青空白常玄陰后"[sign*(B.index(x)-B.index(n)) % 12]
    return "".join(at(n) for n in reversed(NOBLE[g]))


def lessons(day, d):
    g, b = day
    l = g + shift(HOME[g], d) + b + shift(b, d)
    return "".join(shift(HOME.get(x, x), d) for x in l), l


def label(day, d, x):
    return xun(day, x) + kin(day[0], x) + pair(day[0], d, x)


def check_panels():
    fuyin = load("licheng-fuyin-2774-r1.json")
    selection = load("licheng-61-2777-r1.json")
    records = data["rows"]
    assert [(r["day"], r["ju"]) for r in records] == [
        (G[i]+B[i], 1) for i in range(10)] + [("丁卯", 3), ("庚午", 5)]
    differences = []
    day_night_distinct = [0, 0]
    for r in records:
        day, j, chart = r["day"], r["ju"], r["diagram"]
        d = (1-j) % 12
        up, down = lessons(day, d)
        assert up == r["upper_1234"] and down == r["lower_1234"]
        above = "".join(pair(day[0], d, u) for u in reversed(up))
        assert r["above_4321"].translate(CANON) == above, (day, above)
        for block, symbols in enumerate([chart, up]):
            for branch in symbols:
                night, light = pair(day[0], d, branch)
                day_night_distinct[block] += (night != light)
        if j == 1:
            assert chart == fuyin[day, j]
        else:
            assert chart == {"丁卯": "丑亥酉", "庚午": "戌午寅"}[day]
            assert selection[day, j] == {"丁卯": "亥酉未", "庚午": "戌午寅"}[day]
        assert len(chart) == 3
        for i, (branch, raw) in enumerate(zip(chart, r["side"], strict=True), 1):
            actual = raw.replace("旬空", "空").translate(CANON)
            expected = label(day, d, branch)
            assert len(actual) == 4
            for field, observed, calc in zip(("干", "亲", "夜", "昼"), actual, expected, strict=True):
                if observed != calc:
                    differences.append((day, j, i, field, observed, calc))
    print("12 diagrams; 96 lesson characters, 96 lesson general marks, 144 side fields")
    print(differences)
    assert day_night_distinct == [31, 40]
    assert differences == [
        ("甲子", 1, 2, "干", "乙", "己"), ("乙丑", 1, 2, "干", "己", "乙"),
        ("丙寅", 1, 1, "干", "乙", "己"), ("丁卯", 1, 3, "亲", "文", "兄")]


def controls():
    old = load("licheng-61-2777-r1.json")
    for day, j, candidates in (("乙丑", 3, "亥"), ("乙酉", 6, "午亥")):
        up, down = lessons(day, 1-j)
        attacks = "".join(u for u, b in zip(up, down) if kin(b, u) == "財")
        assert attacks == candidates
        comparable = [u for u in attacks if B.index(u) % 2 == G.index(day[0]) % 2]
        assert comparable == ["亥"]
    assert lessons("乙酉", 7) == ("亥午辰亥", "乙亥酉辰")
    assert old["乙丑", 3] == "亥酉酉" and old["乙酉", 6] == "午丑申"
    assert shift("酉", 10) == "未"
    assert label("乙丑", 10, "未") == "辛財蛇白"
    assert label("乙丑", 10, "酉") == "癸官后玄"
    assert [kin(b, a) for b, a in zip("未酉亥", "酉亥乙")] == ["子"]*3
    assert [label("乙酉", 7, x) for x in "亥午丑申"] == ["丁文合蛇", "空子陰空", "己財青后", "甲官貴勾"]
    for s, void in (("亥午丑", "012"), ("午丑申", "120")):
        assert "".join(shift(s[0], 7*i) for i in range(3)) == s
        assert "".join(str(int(xun("乙酉", x) == "空") +
                           2*int(xun("乙酉", shift(x, -7)) == "空")) for x in s) == void
    assert shift("亥", 7) == "午" and shift("午", 7) == "丑"
    for row in data["references"]:
        day, chain = row["day"], row["diagram"]
        assert chain == "午丑申"
        assert "".join(xun(day, x) for x in chain) == row["xun"]
        assert "".join(str(int(xun(day, x) == "空") +
                           2*int(xun(day, shift(x, -7)) == "空")) for x in chain) == row["void"]
        assert pair(day[0], 7, "午")[::-1] == row["day_night"]
    assert pair("壬", 7, "午")[0] == pair("乙", 10, "亥")[0] == "玄"
    print("PASS two controls. Void codes 0 real / 1 xun / 2 seated")


if __name__ == "__main__":
    check_panels()
    controls()
