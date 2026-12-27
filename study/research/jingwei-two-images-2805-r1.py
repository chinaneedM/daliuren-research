"""Map the two scan layouts by chart, then compare narrowly scoped cross-references."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jingwei-two-images-2805-r1.json"
X = runpy.run_path(str(HERE / "xin-eleven-2803-r1.py"))
M = X["M"]
WIT = {"J39": 6006,
       "J40": 6007,
       "J41": 6008,
       "J42": 6009,
       "J48": 6010,
       "J49": 6011,
       "J54": 6012,
       "J55": 6013,
       "J60": 6014,
       "J61": 6015,
       "J68": 6016,
       "J69": 6017,
       "J70": 6018,
       "J71": 6019,
       "J74": 6020,
       "J75": 6021,
       "J94": 6022,
       "J95": 6023,
       "J114": 6024,
       "J115": 6025,
       "J126": 6026,
       "J127": 6027,
       "J134": 6028,
       "J135": 6029,
       "J154": 6030,
       "J155": 6031,
       "G13": 2808,
       "G14": 6032,
       "G15": 6033,
       "G16": 6034,
       "G17": 6035,
       "G18": 6036,
       "G19": 6037,
       "G20": 6038,
       "G21": 6039,
       "G22": 6040,
       "G27": 6041,
       "G32": 6042,
       "G35": 6043,
       "G37": 6044,
       "G42": 6045}
# J and G: main vertical columns only. Later marks do not substitute for the printed line.
OBS = [
    ("甲子", 7, 41, "寅申寅", "寅申寅"),
    ("乙丑", 5, 42, "巳丑酉", "巳丑酉"),
    ("戊辰", 7, 49, "巳亥巳", "巳亥巳"),
    ("辛未", 11, 55, "寅辰午", "寅辰午"),
    ("甲戌", 6, 60, "子未寅", "子未寅"),
    ("甲戌", 10, 61, "申亥寅", "申亥寅"),
    ("戊寅", 10, 69, "申亥寅", "申亥寅"),
    ("己卯", 9, 71, "未亥卯", "未亥卯"),
    ("辛巳", 11, 75, "寅辰午", "寅辰午"),
    ("辛卯", 11, 95, "巳未酉", "巳未酉"),
    ("辛丑", 7, 115, "亥未辰", "亥未辰"),
    ("辛丑", 11, 115, "卯巳未", "卯巳未"),
    ("丁未", 7, 127, "巳丑丑", "巳丑丑"),
    ("辛亥", 11, 135, "丑卯巳", "丑卯巳"),
    ("辛酉", 11, 155, "丑卯巳", "丑卯巳"),
]


def coord(day, j):
    i, = [i for i in range(60) if day == M["G"][i % 10] + M["B"][i % 12]]
    assert 1 <= j <= 12
    p = 40 + 2*i + (j > 6)
    g, half = divmod(p-37, 4)
    c, r = divmod((j-1) % 6, 3)
    return dict(j_title=p-p%2, j=p, g=g+13, g_quarter=["上右", "上左", "下右", "下左"][half],
                cell="右左"[c] + "上中下"[r])


def replay():
    web = X["P"]["W"]["witnessed"]()
    rows, index = [], {}
    for day, j, p, first, second in OBS:
        k, d = (day, j), (1-j) % 12
        pos = coord(*k)
        assert pos["j"] == p and first == second and k not in index
        wits = [WIT["J"+str(p)], WIT["G"+str(pos["g"])]]
        assert WIT["J"+str(pos["j_title"])] and WIT["G"+str(13+(pos["j_title"]-37)//4)]
        item = dict(day=day, ju=j, position=pos, witnesses=wits, J=first, G=second,
                    transcription=web[day, d]["observed_trans"])
        rows.append(item)
        index[k] = first
    assert [(r["day"], r["ju"], r["transcription"]) for r in rows
            if r["J"] != r["transcription"]] == [("甲戌", 6, "子子寅")]
    assert M["chain"]("子", 7) == index["甲戌", 6] == "子未寅"
    assert all(r["triple"] == index[r["day"], 11] for r in X["replay"]()["rows"])
    assert index["辛丑", 7] == "亥未辰"
    # The pairs below are computed. The Ding Shi cells have no day/night columns.
    links = []
    for k, ref, side, expected in [(("甲戌", 6), ("乙丑", 5), 1, "青"),
                                    (("甲戌", 10), ("乙丑", 5), 0, "青"),
                                    (("丁未", 7), ("戊辰", 7), 1, "常")]:
        d = (1-k[1]) % 12
        e = (1-ref[1]) % 12
        x = index[k][0]
        assert M["generals"](k[0][0], d, x)[side] == expected
        pairs = [M["generals"](ref[0][0], e, b) for b in index[ref]]
        hits = [(i+1, "昼夜"[s], b, M["shift"](b, -e)) for i, b in enumerate(index[ref])
                for s in range(2) if pairs[i][s] == expected]
        links.append(dict(source=list(k), cited=list(ref), requested="昼夜"[side]+expected,
                          first=x, under=M["shift"](x, -d), target_pairs=pairs,
                          possibilities=[list(z) for z in hits]))
    assert links[0]["possibilities"] == links[1]["possibilities"] == [
        [1, "昼", "巳", "酉"], [2, "夜", "丑", "巳"]]
    assert links[2]["possibilities"] == [[1, "昼", "巳", "亥"], [3, "昼", "巳", "亥"]]
    assert [x["under"] for x in links] == ["巳", "巳", "亥"]
    return dict(witness_by_scan=WIT, diagrams=rows, links=links)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 15 paired cells / 1 transcription difference / 6 Xin eleven / 3 reference scopes")
