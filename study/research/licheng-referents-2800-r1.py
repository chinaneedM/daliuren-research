"""Compare the head phrase, attached general, diagram and linked clause separately."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/licheng-referents-2800-r1.json"
P = runpy.run_path(str(HERE / "returning-six-2796-r1.py"))
M = P["M"]
# Do not expand a single handwritten name into a pair.
ROWS = [
    ("己卯", 2, 5732, 5929, 5930, "寅卯", "蛇虎", "丑子亥", ["蛇虎", "贵常", "后玄"]),
    ("己未", 8, 5915, 5951, 5952, "子未", "贵勾", "巳戌卯", ["虎玄", "朱朱", "玄虎"]),
    ("己卯", 8, 5852, 5935, 5975, "巳子", "虎玄", "巳戌卯", ["玄", "朱", "虎"])]
# Row number, target, localized target text, role of the quotation.
REFS = [(0, "乙丑", 4, "丑辰", "昼蛇", 5885), (1, "甲子", 8, "子未", "加临", 5976),
        (1, "乙丑", 2, "子丑", "昼贵", 5885), (1, "己丑", 4, "子卯", "夜勾", 5738),
        (2, "丁卯", 8, "巳子", "加临", 5885), (2, "己巳", 7, "巳亥", "昼虎", 5886),
        (2, "乙丑", 5, "巳酉", "夜玄", 5752)]


def replay():
    lc = json.loads((HERE.parent / "data/licheng-overlays-2795-r1.json").read_bytes())
    web = P["W"]["witnessed"]()
    rows, links = [], []
    for day, j, plate, chart, cont, phrase, tail, x, ink in ROWS:
        d = (1-j) % 12
        u, l, t, a = M["analyze"](day, d)
        key = next(k for k in range(60) if M["G"][k % 10]+M["B"][k % 12] == day)
        number = (key % 5)*12+j
        hit, = [s for s in lc["hits"][str(733+key//5)]
                if int(s.split(":")[0]) == number]
        assert hit.split(":")[-1] == phrase
        assert M["shift"](phrase[1], d) == phrase[0]
        assert web[day, d]["observed_trans"] == M["chain"](x[0], d) == x
        pairs = [M["generals"](day[0], d, b) for b in x]
        assert all(len(p) == len(ink[0]) for p in ink)
        assert ink == [p[-len(ink[0]):] for p in pairs]
        roles = [phrase[0], x[0]]
        who = [name for b, name in zip(roles, ["phrase", "initial"], strict=True)
               if M["generals"](day[0], d, b) == tail]
        pos = lambda b: "".join(str(i+1) for i, k in enumerate(u) if k == b)
        h = P["xun"](day)
        rows.append(dict(day=day, ju=j, licheng=plate, jiying=chart, following=cont,
                         upper=u, lower=l, thieves=t, attacks=a, head=phrase, end_pair=tail,
                         head_positions=pos(phrase[0]), initial_positions=pos(x[0]),
                         head_pair=M["generals"](day[0], d, phrase[0]), triple=x,
                         initial_seat=M["shift"](x[0], -d), ink=ink, calculated=pairs,
                         matches=who, hidden="".join(h[b] for b in x),
                         void="".join(b for b in M["B"] if h[b] == "空")))
    assert [r["matches"] for r in rows] == [["initial"], ["phrase"], ["phrase", "initial"]]
    assert [r["thieves"] for r in rows] == ["4", "1234", "12"]
    assert [r["hidden"] for r in rows] == ["丁丙乙", "丁壬乙", "辛甲己"]
    assert rows[0]["head_pair"][0] == "朱" and rows[0]["initial_seat"] == "寅"
    assert rows[1]["initial_seat"] in rows[1]["void"] and "巳" not in rows[1]["void"]
    assert rows[2]["initial_seat"] not in rows[2]["void"] and "申" in rows[2]["void"]
    for n, day, j, title, label, witness in REFS:
        r, d = rows[n], (1-j) % 12
        assert M["shift"](title[1], d) == title[0]
        pair = M["generals"](day[0], d, title[0])
        assert title[0] == web[day, d]["observed_trans"][0]
        if label == "加临":
            assert title == r["head"] and pair != r["end_pair"]
        else:
            i = "昼夜".index(label[0])
            assert pair[i] == label[1] == r["end_pair"][i]
            assert title[0] == (r["triple"][0] if n == 0 else r["head"][0])
        # The last target has 夜乘蛇 in the running text, despite the table reading 玄.
        written = "青蛇" if day == "乙丑" and j == 5 else pair
        if label != "加临":
            assert (written[i] == label[1]) == (day != "乙丑" or j != 5)
        links.append(dict(source=r["day"]+str(r["ju"]), target=day+str(j),
                          witness=witness, target_phrase=title, calculated=pair, text_pair=written, cited_for=label))
    return dict(rows=rows, links=links)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 3 distinct scopes / 7 references incl. a text mismatch / 3 hidden-stem triples / 6 double + 3 single")
