"""Xin Chou in NCL 06558, PDF 2. Test the statements without completing unclear glyphs."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/xinchou-taipei-2807-r1.json"
J = runpy.run_path(str(HERE / "jingwei-two-images-2805-r1.py"))
X, M = J["X"], J["M"]
P, B = X["P"], M["B"]
DAY = "辛丑"
WIT = {str(p): i for i, p in enumerate([602, 603, 604, 605, 606, *range(616, 622)], 6101)}
# Do not silently assign a calculated name to a small mark in the second diagram.
READ = [(603, 7, "辰戌未丑", "辛辰丑未", "亥未辰", ["青六", "螣白", "陰陰"]),
        (617, 11, "子寅卯巳", "辛子丑卯", "卯巳未", ["玄□", "后□", "□青"])]
NORM = str.maketrans("六螣白陰", "合蛇虎阴")


def empty_flags(b, d):
    table = P["xun"](DAY)
    return [table[b] == "空", table[M["shift"](b, -d)] == "空"]


def possible(triple, ink, col):
    return X["fit"]([(b, pair[col].translate(NORM)) for b, pair in zip(triple, ink, strict=True)
                     if pair[col] != "□"])


def constraints(last, stem_top, lc):
    assert last == stem_top == "辰"
    assert lc["caption"] == "未巳" and lc["normalized"] == "蛇虎"
    checks = {}
    pool = []
    for b in B:
        under = M["shift"](b, -6)
        pair = M["generals"]("辛", 6, b)
        self_empty, below_empty = empty_flags(b, 6)
        flags = dict(last_controls=M["OVER"][M["ELEM"][last]] == M["ELEM"][b],
                     over_void=below_empty, either_void=self_empty or below_empty,
                     taipei_initial_pair=pair == "青合", above_si=under == lc["caption"][1],
                     licheng_first_word=b == lc["caption"][0], licheng_general_pair=pair == lc["normalized"])
        pool.append(dict(upper=b, lower=under, pair=pair, empty=[self_empty, below_empty], tests=flags))
        for name, yes in flags.items():
            checks[name] = checks.get(name, "") + (b if yes else "")
    assert checks == dict(last_controls="子亥", over_void="戌亥", either_void="辰巳戌亥",
                          taipei_initial_pair="亥", above_si="亥", licheng_first_word="未",
                          licheng_general_pair="未")
    assert set(checks["last_controls"]) & set(checks["either_void"]) == {"亥"}
    # Independent of any general order, even if both directions are allowed at both starts.
    assert not set(checks["above_si"]) & set(checks["licheng_first_word"])
    # A changed start/direction cannot give the same side's general twice on distinct branches.
    assert not X["fit"]([("亥", "蛇"), ("未", "蛇")])
    assert not X["fit"]([("亥", "虎"), ("未", "虎")])
    return dict(candidates=pool, survivors=checks)


def replay():
    order = [P["Z"]["position"](i) for i in range(720)]
    gap = runpy.run_path(str(HERE / "jiying-boundaries-2799-r1.py"))["replay"]()
    slots = gap["boundaries"][7]["intervening_diagram_slots"]
    five = runpy.run_path(str(HERE / "jiying-five-2798-r1.py"))["replay"]()
    blue = runpy.run_path(str(HERE / "xin-jiying-2804-r1.py"))["replay"]()
    ret = P["replay"]()["rows"]
    eleven = X["replay"]()["rows"]
    lc = ret[3]
    assert lc["day"] == eleven[3]["day"] == DAY and lc["diagram"] == "□未辰"
    assert {x["day"] for x in five["charts"]} == {r["day"] for r in ret} - {DAY}
    assert {x["day"] for x in blue["blue"]} == {r["day"] for r in eleven} - {DAY}
    assert blue["absent_in_blue"] == DAY
    jw = {r["ju"]: r for r in J["replay"]()["diagrams"] if r["day"] == DAY}
    rows = []
    for page, ju, top, bottom, trans, ink in READ:
        d = (1-ju) % 12
        ordinal, = [i+1 for i, row in enumerate(order) if row == (DAY, ju, top)]
        assert (ordinal, slots.index(DAY+str(ju))+1) == (444+ju, 12+ju)
        top2, bottom2, thief, direct = M["analyze"](DAY, d)
        assert (top, bottom, thief, direct) == (top2, bottom2, "", "" if ju == 7 else "3")
        assert jw[ju]["J"] == jw[ju]["G"] == trans
        assert trans == (lc["calculated"] if ju == 7 else eleven[3]["triple"])
        ground = "".join(M["shift"](b, -d) for b in trans)
        names = [M["generals"]("辛", d, b) for b in trans]
        for pair, model in zip(ink, names, strict=True):
            assert all(c in ("□", m) for c, m in zip(pair.translate(NORM), model, strict=True))
        fits = [possible(trans, ink, c) for c in [0, 1]]
        voids = [empty_flags(b, d) for b in trans]
        if ju == 7:
            assert fits == [["午顺"], ["寅逆"]]
            assert ground == "巳丑戌" and names == ["青合", "蛇虎", "阴阴"]
            assert voids == [[False, True], [False, False], [True, False]]
            assert trans[1] == lc["branch_from_pair"] and trans[0] == lc["from_under"]
            assert [b for b in B if len(set(M["generals"]("辛", d, b))) == 1] == ["辰", "戌"]
            assert five["charts"][0]["chart_pairs"][2] == names[2]
            assert all({r["triple"][k-1] for k in r["positions"]} == {"未"}
                       for r in five["references"])
            assert M["generals"]("辛", d, "丑") == "虎蛇"
        else:
            assert ground == "丑卯巳" and names == ["玄蛇", "后合", "蛇青"]
            assert voids == [[False, False], [True, False], [False, True]]
            assert fits == [["午顺"], ["子逆", "寅顺"]]
            assert X["fit"]([("卯", "蛇"), ("未", "青")]) == ["寅顺"]
            assert eleven[3]["clause"] == "武蛇" and eleven[3]["unrestricted_night"] == ["寅顺", "辰逆"]
            assert set(fits[1]) & set(eleven[3]["unrestricted_night"]) == {"寅顺"}
            assert M["generals"]("辛", d, top[0])[0] == "空"
            assert M["ELEM"][trans[0]] == "木" and M["ELEM"][bottom[2]] == "土"
            assert M["OVER"]["木"] == "土"
        rows.append(dict(ju=ju, page=page, witness=WIT[str(page)], ordinal=ordinal,
                         slot_in_81=slots.index(DAY+str(ju))+1, upper=top, lower=bottom,
                         triple=trans, ink=ink, fits_from_clear_ink=fits, computed=names,
                         under=ground, empty_self_and_ground=voids, jingwei=jw[ju]["witnesses"]))
    boundaries = []
    for page, ju, top, triple in [(606, 8, "卯申午亥", "卯申丑"), (621, 12, "亥子寅卯", "寅卯辰")]:
        assert order[443+ju] == (DAY, ju, top)
        assert triple == M["chain"](triple[0], (1-ju) % 12)
        boundaries.append(dict(page=page, next_ju=ju, upper=top, triple=triple))
    return dict(page_witnesses=WIT, rows=rows, next_charts=boundaries,
                seven=constraints(rows[0]["triple"][-1], rows[0]["upper"][0], lc),
                seven_text={"604": "日上克用，末克初", "605": "昼青龙发用，夜六合，初传马落空"},
                eleven_text={"617": "蛇在支，中传空亡", "618": "卯上玄武，蛇加宅，分昼夜",
                             "619": "一克下", "620": "初卯乘蛇克宅，中末空陷"},
                eleven_night_with_gloss=["寅顺"], licheng_7=[5918, 5781], licheng_11=[5781])


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 2 NCL plates / 2 boundaries / 12 initial candidates / 2 void types / no supplied glyphs")
