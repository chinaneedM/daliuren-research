"""Count literal Yichou-five references by occurrence, not by referring chart."""
from collections import Counter
from pathlib import Path
import json
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/yichou-references-2802-r1.json"
O = runpy.run_path(str(HERE / "licheng-overlays-2795-r1.py"))
M = O["M"]
VOLUME_WITNESSES = [5885, 5886, 3467, 3447, 3448, 3449, 3450, 3470, 3452, 3453, 3454, 3469]
# Editorial reading of the adjacent clause, independent of the calculation.
CODES = {"A": "巳加酉", "S": "巳加酉又夜武同", "N": "夜武", "D": "昼龙",
         "B": "昼青夜武俱", "T": "子加巳夜青", "X": "申加巳昼青后接局名"}
LOCATORS = [
    (734, 152, "己巳", 1, "D"),
    (734, 243, "己巳", 7, "N"),
    (734, 258, "己巳", 8, "N"),
    (734, 600, "辛未", 7, "N"),
    (734, 613, "辛未", 8, "N"),
    (735, 227, "甲戌", 6, "T"),
    (735, 280, "甲戌", 10, "X"),
    (735, 720, "丁丑", 5, "A"),
    (736, 244, "己卯", 8, "N"),
    (736, 888, "癸未", 5, "A"),
    (737, 362, "乙酉", 5, "B"),
    (737, 856, "戊子", 5, "A"),
    (738, 247, "己丑", 8, "N"),
    (738, 627, "辛卯", 11, "N"),
    (738, 879, "癸巳", 5, "A"),
    (739, 420, "乙未", 8, "N"),
    (739, 718, "丁酉", 5, "A"),
    (740, 192, "己亥", 4, "D"),
    (740, 234, "己亥", 7, "N"),
    (740, 249, "己亥", 8, "N"),
    (740, 538, "辛丑", 4, "N"),
    (740, 549, "辛丑", 5, "A"),
    (740, 551, "辛丑", 5, "N"),
    (741, 391, "乙巳", 7, "N"),
    (742, 201, "己酉", 5, "B"),
    (744, 243, "己未", 7, "N"),
    (744, 553, "辛酉", 5, "S"),
]


def extract(raw):
    assert O["L"]["extract"](raw) == O["VOLS"]
    hits = []
    for vol in O["VOLS"]:
        v = vol["volume"]
        for i, s in enumerate(raw[str(v)]):
            for match in re.finditer("乙丑五局", s):
                # Some clauses share a line with the next title. Compare actual offsets.
                starts = vol["lines"]
                idx = max(k for k, n in enumerate(starts) if n <= i)
                if i == starts[idx] and match.start() < O["L"]["HEAD"].search(s).start():
                    idx -= 1
                day, j, _ = O["L"]["Z"]["position"]((v-733)*60+idx)
                hits.append((v, i, day, j))
    assert hits == [(733, 391, "乙丑", 5)] + [r[:4] for r in LOCATORS]


def replay():
    table = O["W"]["witnessed"]()
    forms, claims = [], []
    for j, w, x, ink in [(2, 5986, "子亥戌", ["贵", "后", "阴"]),
                         (4, 5988, "丑戌未", ["蛇", "阴", "虎"]),
                         (5, 5990, "巳丑酉", ["青玄", "蛇青", "玄蛇"])]:
        d = (1-j) % 12
        assert table["乙丑", d]["observed_trans"] == x
        pairs = [M["generals"]("乙", d, b) for b in x]
        assert all(p.startswith(g) for p, g in zip(pairs, ink, strict=True))
        forms.append(dict(ju=j, diagram=w, continuation=w+1, triple=x, ink=ink, computed=pairs))
    assert forms[-1]["ink"][0][1] == "玄" and forms[-1]["ink"][2][1] == "蛇"
    assert M["shift"]("巳", 8) == "丑" and M["shift"]("酉", 8) == "巳"
    for v, n, day, j, code in LOCATORS:
        starts = O["VOLS"][v-733]["lines"]
        idx = max(i for i, start in enumerate(starts) if start < n)
        if n in starts:
            assert (v, n) in {(737, 362), (737, 856), (744, 553)}
        assert O["L"]["Z"]["position"]((v-733)*60+idx)[:2] == (day, j)
        d = (1-j) % 12
        initial = table[day, d]["observed_trans"][0]
        at = M["shift"](initial, -d)
        pair = M["generals"](day[0], d, initial)
        if code in "ASB":
            assert initial+at == "巳酉"
        if code in "DB":
            assert pair[0] == "青"
        if code in "NSB":
            assert initial == "巳"
        elif code == "T":
            assert (initial, at, pair) == ("子", "巳", "蛇青")
        elif code == "X":
            assert (initial, at, pair) == ("申", "巳", "青蛇")
        claims.append(dict(volume=v, line=n, day=day, ju=j, clause=code,
                           initial_from_table=initial, seat=at, computed=pair))
    assert Counter(c["clause"] for c in claims) == dict(A=6, S=1, N=14, D=2, B=2, T=1, X=1)
    assert len({(c["day"], c["ju"]) for c in claims}) == 26 and len(claims) == 27
    night = [c for c in claims if c["clause"] in "NB"]
    exceptions = [c for c in night if c["computed"][1] != "玄"]
    assert len(night) == 16 and [(r["volume"], r["line"], r["computed"]) for r in exceptions] == [
        (738, 627, "后合")]
    assert sum(c["initial_from_table"] == "巳" for c in claims) == 25
    assert sum(c["clause"] == "S" and c["computed"][1] == "玄" for c in claims) == 1
    # The source of the outlying citation, checked against a second work.
    day, d, x = "辛卯", 2, "巳未酉"
    assert table[day, d]["observed_trans"] == x
    assert M["analyze"](day, d)[0] == "子寅巳未"
    ink = ["后合", "蛇青", "合虎"]
    assert [M["generals"]("辛", d, b) for b in x] == ink
    assert M["shift"]("寅", -d) == "子" and M["generals"]("辛", d, "亥")[1] == "玄"
    assert "玄" not in "".join(ink)
    counter = dict(day=day, ju=11, licheng=5741, diagram=5992, continuation=[5993, 5994],
                   triple=x, chart_pairs=ink, gloss_night="合", referring_text="后玄")
    return dict(control=counter, target=dict(volume=733, heading=391, gloss=404, text_pair="青蛇"),
                manuscript=forms, sources=dict(zip(map(str, range(733, 745)), VOLUME_WITNESSES,
                                                   strict=True)), reading=CODES, links=claims,
                explicit_night=len(night), agrees_on_citing_chart=len(night)-len(exceptions))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        extract(json.loads(Path(sys.argv[1]).read_bytes()))
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 26 charts, 27 references / 15 of 16 explicit night links agree / 4 manuscript charts")
