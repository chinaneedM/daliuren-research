"""Recheck Cuiyan V against the 179 diagrams. Separate the second hour from the printed plate."""
from pathlib import Path
import re
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/cuiyan-other-cases-2817-r1.json"
A = runpy.run_path(str(HERE / "munong-scan-crosswalk-2816-r1.py"))
F, M, B, G = A["F"], A["M"], A["B"], A["G"]
WIT = {
    "C245": 6230, "C251": 6231, "C252": 6232, "C253": 6233, "C258": 6234,
    "C259": 6235, "C260": 6236, "C261": 6237, "C262": 6238, "C267": 6239,
    "C268": 6240, "C269": 6241, "C271": 6242, "C273": 6243, "C277": 6244,
    "C280": 6245, "C281": 6246, "C283": 6247, "C284": 6248, "C286": 6249,
    "C287": 6250, "C294": 6251, "C296": 6252, "F221": 6253, "F227": 6254,
    "F228": 6255, "F243": 6256,
    "S5a": 5700, "S5b": 5704, "Guide": 931, "month_table": 2249,
}
# C: page, day+hour+general, right-to-left lessons, top-to-bottom transmissions.
# Branch glyphs normalized. A dash is absence of a second plate, not illegibility.
READ = """2740-07 245右 己未辰酉 子巳子巳 己子未子 巳戌卯
2740-08 245左 甲子巳亥 申寅午子 甲申子午 寅申寅
2740-18 251左 己亥未亥 亥卯卯未 己亥亥卯 未亥卯
2740-20 252左 丙子辰戌 亥巳午子 丙亥子午 午子午
2740-21 253右 癸卯卯未 巳酉未亥 癸巳卯未 酉丑巳
2741-03 258左 辛卯寅午 寅午未亥 辛寅卯未 未亥卯
2741-04 259右 己巳巳子 寅酉子未 己寅巳子 酉辰亥
2741-07 260左 癸未午戌 巳酉亥卯 癸巳未亥 酉丑巳
2741-09a 261左262右 丙辰辰辰 巳巳辰辰 丙巳辰辰 巳申寅
2741-09b 261左262右 丙辰酉辰 — — 午丑申
2742-09 267左 庚申丑申 卯戌卯戌 庚卯申卯 戌巳子
2742-11 268左269右 癸卯子戌 亥酉丑亥 癸亥卯丑 丑亥酉
2743-D04 271左 丁未卯戌 寅酉寅酉 丁寅未寅 酉辰亥
2743-J03 273左右 乙酉巳戌 酉寅寅未 乙酉酉寅 未子巳
2743-J09 277右 甲午午巳 丑子巳辰 甲丑午巳 子亥戌
2744-04 280右 丙寅寅酉 子未酉辰 丙子寅酉 子未寅
2744-06 281左 癸卯申卯 申卯戌巳 癸申卯戌 卯戌巳
2744-09 283左 丙戌丑申 子未巳子 丙子戌巳 子未寅
2744-10 284右 己亥未卯 卯亥未卯 己卯亥未 未卯亥
2744-13 286右 甲寅卯申 未子未子 甲未寅未 子巳戌
2744-14 286左 甲戌未申 卯辰亥子 甲卯戌亥 辰巳午
2744-16 287左 丙午午酉 申亥酉子 丙申午酉 申亥寅
2745-05 294左右 乙卯巳丑 子申亥未 乙子卯亥 未卯未
2745-08 296右 乙酉未子 酉寅寅未 乙酉酉寅 未子巳"""
F_READ = {
    "2740-08": ["F221", "寅申寅"], "2741-03": ["F227", "未亥卯"],
    "2741-04": ["F227", "酉辰亥"], "2741-07": ["F228", "酉丑巳"],
    "2741-09a": ["F228", "巳申寅"], "2741-09b": ["F228", "午丑申"],
    "2745-05": ["F243", "未卯亥"], "2745-08": ["F243", "未子巳"],
}


def date_options():
    table = [G[n % 10] + B[n % 12] for n in range(60)]
    choices = []
    for m, first, size in [(2, "辛未", 29), (3, "庚子", 30)]:
        distance = (table.index("癸未") - table.index(first)) % 60
        choices.append(dict(month=m, first=first, size=size, offset=distance,
                            lunar_day=(distance + 1 if distance < size else None)))
    assert [x["offset"] for x in choices] == [12, 43]
    assert [x["lunar_day"] for x in choices] == [13, None]
    old = json.loads((DATA.parent / "cuiyan-s5-commission-exam-crosswalk-2741-r1.json").read_bytes())
    assert old["calendar_results"][6] == ["07", 29, 12, "1637-03-09"]
    assert old["solar"][6][-1] == "亥"
    assert M["shift"]("午", 4) == "戌"
    return dict(title_month={"C260": 3, "F228": 3, "Guide": 2, "S5": None},
                month_trials=choices, prior_solar_for_month_two=old["solar"][6])


def replay():
    catalog = json.loads((DATA.parent / "cuiyan-edition-structure-2746-r1.json").read_bytes())
    old = {t[0]: t for t in catalog["s_rows"]}
    assert len(old) == 95 and len({t[1] for t in old.values()}) == 94
    prev = A["replay"]()
    assert prev == json.loads(A["DATA"].read_bytes())
    p = {r["key"]: r for r in json.loads(A["P"]["DATA"].read_bytes())["rows"]}
    candidates = {r["key"] for r in json.loads(A["C"]["DATA"].read_bytes())["hypothetical_single_changes"]}
    assigned = {i: A["plate"](t[5], t[6]) for i, t in old.items()}
    keys = {i: k for i, k in assigned.items() if k in p}
    assert len(set(assigned.values())) == 87 and len(keys) == 22 and len(set(keys.values())) == 21
    assert [i for i, k in assigned.items() if k.startswith("乙卯")] == ["2745-05"]
    assert [i for i, k in keys.items() if k in candidates] == ["2740-08", "2740-21", "2741-04"]
    rows, variants = {}, {}
    for line in READ.splitlines():
        i, site, title, u, l, t = line.split()
        assert i not in rows
        day, d = title[:2], A["offset"](*title[2:])
        key = A["plate"](day, d)
        assert key == assigned[i]
        calc = F["choose"](day, d)
        kind = "prose" if i == "2741-09b" else "diagram"
        if kind == "diagram":
            assert (u, l) == (calc["upper"], calc["lower"]), i
        else:
            assert u == l == "—" and old[i][1] == old["2741-09a"][1]
        visible, proposed, guide = old[i][7:]
        if visible != t:
            variants[i] = [visible, t]
        if i in F_READ:
            assert F_READ[i][1] == proposed
        if i in keys:
            assert t == proposed == M["chain"](t[0], d)
            assert t[0] == p[key]["observed"] and t[0] in calc["by_rank"]
        rows[i] = dict(site=site, witnesses=[WIT["C"+n] for n in re.findall(r"\d+", site)],
                       lines=old[i][2:4], key=key, hour=title[2], general=title[3], kind=kind,
                       upper=u, lower=l, scan=t, visible_S=visible, prior_normalized=proposed,
                       prior_guide=guide, calculation=calc, offset=d)
    assert rows.keys() == set(keys) | {"2741-09a", "2745-05"}
    assert sum(rows[i]["kind"] == "diagram" for i in keys) == 21
    assert sum(len(variants[i][0]) < 3 for i in keys if i in variants) == 7
    assert len(variants) == 10 and variants["2745-05"] == ["未卯亥", "未卯未"]
    assert [i for i in keys if rows[i]["scan"] != rows[i]["prior_guide"]] == ["2741-09b"]
    hour = rows["2741-09b"]
    assert (hour["offset"], hour["calculation"]["thief"], hour["calculation"]["attack"]) == (7, "34", "12")
    assert hour["calculation"]["eligible"] == "午" and M["chain"]("子", 7) == hour["prior_guide"]
    assert rows["2741-09a"]["offset"] == 0
    y = rows["2745-05"]
    assert y["key"] == "乙卯5" and y["calculation"]["attack"] == "4" and not y["calculation"]["thief"]
    assert [d for d in range(12) if M["chain"]("未", d) == y["scan"]] == []
    assert M["chain"]("未", 8) == y["prior_normalized"] == "未卯亥"
    assert A["plate"]("乙卯", A["offset"]("巳", "子")) == "乙卯6"
    exceptions = {
        "rank_first": [i for i, k in keys.items() if rows[i]["scan"][0] not in p[k]["rank_first"]],
        "depth_after_parity": [i for i, k in keys.items() if rows[i]["scan"][0] not in p[k]["depth_after_parity"]],
    }
    assert exceptions == dict(rank_first=["2740-20", "2742-09", "2743-J09", "2744-13"],
                              depth_after_parity=["2740-18", "2741-03", "2742-11"])
    prior_keys = {r["key"] for r in prev["rows"]}
    common = sorted(set(keys.values()) & prior_keys)
    assert len(common) == 5 and len(prior_keys | set(keys.values())) == 36
    return dict(witnesses=WIT, F=F_READ, sun=date_options(), matches=keys, reading_pairs=variants,
                tested_choices=exceptions, shared_with_munong=common, rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 95 -> 22 / 21 plates + 1 prose / 2 controls / 36 shared-study keys / 2 month trials")
