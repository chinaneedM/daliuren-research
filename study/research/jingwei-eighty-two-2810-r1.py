"""Regenerate the direct-attack census before consulting either scan or the old index."""
from collections import Counter
from itertools import permutations, product
from hashlib import sha256
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jingwei-eighty-two-2810-r1.json"
F = runpy.run_path(str(HERE / "jingwei-forks-2809-r1.py"))
M = F["M"]
B = F["PRIOR"]["B"]
WIT = {**F["PRIOR"]["WIT"], **B["WIT"],
       "J50": 6123,
       "J51": 6124,
       "J53": 6125,
       "J56": 6126,
       "J59": 6127,
       "J62": 6128,
       "J64": 6129,
       "J73": 6130,
       "J79": 6131,
       "J81": 6132,
       "J86": 6133,
       "J91": 6134,
       "J99": 6136,
       "J98": 6135,
       "J119": 6137,
       "J128": 6138,
       "J131": 6139,
       "J133": 6141,
       "J132": 6140,
       "J139": 6143,
       "G38": 6144,
       "J138": 6142,
       "J157": 6145,
       "J159": 6146,
       }
# Each scan checked independently. A box remains a box, even if an alternative is obvious.
OBS = [
    ("甲子7", 41, "寅申寅", "寅申寅"),
    ("丁卯3", 46, "丑亥酉", "丑亥酉"),
    ("丁卯9", 47, "未亥卯", "未亥卯"),
    ("丁卯12", 47, "辰巳午", "辰巳午"),
    ("戊辰6", 48, "子未寅", "子未寅"),
    ("戊辰7", 49, "巳亥巳", "巳亥巳"),
    ("己巳6", 50, "酉辰亥", "酉辰亥"),
    ("己巳9", 51, "酉丑巳", "酉丑巳"),
    ("庚午3", 52, "午辰寅", "午辰寅"),
    ("庚午5", 52, "戌午寅", "戌午寅"),
    ("庚午7", 53, "寅申寅", "寅申寅"),
    ("庚午9", 53, "辰申子", "辰申子"),
    ("庚午11", 53, "申戌子", "申戌子"),
    ("辛未6", 54, "酉辰亥", "酉辰亥"),
    ("辛未8", 55, "巳戌卯", "巳戌卯"),
    ("壬申6", 56, "午丑申", "午丑申"),
    ("癸酉4", 58, "午卯子", "午卯子"),
    ("癸酉6", 58, "卯戌巳", "卯戌巳"),
    ("癸酉9", 59, "酉丑巳", "酉丑巳"),
    ("甲戌3", 60, "午辰寅", "午辰寅"),
    ("甲戌11", 61, "辰午申", "辰午申"),
    ("乙亥5", 62, "未卯亥", "未卯亥"),
    ("丙子6", 64, "子未寅", "子未寅"),
    ("己卯3", 70, "丑亥酉", "丑亥酉"),
    ("己卯5", 70, "未卯亥", "未卯亥"),
    ("己卯9", 71, "未亥卯", "未亥卯"),
    ("庚辰3", 72, "午辰寅", "午辰寅"),
    ("庚辰6", 72, "午丑申", "午丑申"),
    ("庚辰11", 73, "申戌子", "申戌子"),
    ("辛巳6", 74, "未寅酉", "未寅酉"),
    ("癸未5", 78, "巳丑酉", "巳丑酉"),
    ("癸未9", 79, "酉丑巳", "酉丑巳"),
    ("甲申3", 80, "午辰寅", "午辰寅"),
    ("甲申5", 80, "戌午寅", "戌午寅"),
    ("甲申11", 81, "辰午申", "辰午申"),
    ("丁亥5", 86, "未卯亥", "未卯亥"),
    ("戊子4", 88, "寅亥申", "寅亥申"),
    ("己丑5", 90, "巳丑酉", "巳丑酉"),
    ("己丑9", 91, "酉丑巳", "酉丑巳"),
    ("庚寅3", 92, "午辰寅", "午辰寅"),
    ("庚寅5", 92, "戌午寅", "戌午寅"),
    ("庚寅11", 93, "辰午申", "辰午申"),
    ("辛卯3", 94, "丑亥酉", "丑亥酉"),
    ("辛卯9", 95, "□亥卯", "未亥卯"),
    ("癸巳9", 99, "酉丑巳", "酉丑巳"),
    ("甲午3", 100, "戌申午", "戌申午"),
    ("甲午7", 101, "寅□寅", "寅申寅"),
    ("甲午11", 101, "辰午申", "辰午申"),
    ("丁酉8", 107, "未子巳", "未子巳"),
    ("戊戌7", 109, "巳亥巳", "巳亥巳"),
    ("己亥5", 110, "未卯亥", "未卯亥"),
    ("己亥9", 111, "未亥卯", "未亥卯"),
    ("己亥11", 111, "丑卯巳", "丑卯巳"),
    ("庚子3", 112, "午辰寅", "午辰寅"),
    ("庚子7", 113, "寅申寅", "寅申寅"),
    ("庚子11", 113, "辰午申", "辰午申"),
    ("癸卯3", 118, "丑亥酉", "丑亥酉"),
    ("癸卯5", 118, "未卯亥", "未卯亥"),
    ("癸卯9", 119, "酉丑巳", "酉丑巳"),
    ("甲辰3", 120, "戌申午", "戌申午"),
    ("甲辰5", 120, "戌午寅", "戌午寅"),
    ("甲辰8", 121, "寅未子", "寅未子"),
    ("甲辰11", 121, "辰午申", "辰午申"),
    ("戊申6", 128, "子未寅", "子未寅"),
    ("己酉5", 130, "巳丑酉", "巳丑酉"),
    ("己酉8", 131, "未子巳", "未子巳"),
    ("庚戌9", 133, "辰申子", "辰申子"),
    ("辛亥5", 134, "未卯亥", "未卯亥"),
    ("辛亥11", 135, "丑卯巳", "丑卯巳"),
    ("壬子5", 136, "未卯亥", "未卯亥"),
    ("癸丑9", 139, "酉丑巳", "酉丑巳"),
    ("乙卯3", 142, "丑亥酉", "丑亥酉"),
    ("乙卯6", 142, "戌巳子", "戌巳子"),
    ("乙卯9", 143, "未亥卯", "未亥卯"),
    ("乙卯10", 143, "酉子卯", "酉子卯"),
    ("丁巳6", 146, "酉辰亥", "酉辰亥"),
    ("辛酉8", 155, "未子巳", "未子巳"),
    ("壬戌5", 156, "未卯亥", "未卯亥"),
    ("壬戌8", 157, "辰酉寅", "辰酉寅"),
    ("癸亥5", 158, "未卯亥", "未卯亥"),
    ("癸亥9", 159, "酉丑巳", "酉丑巳"),
    ("癸亥11", 159, "丑卯巳", "丑卯巳"),
]


def census():
    counts, selected, parity = Counter(), {}, {}
    for i in range(60):
        day = M["G"][i % 10]+M["B"][i % 12]
        for ju in range(1, 13):
            key = day+str(ju)
            q = F["choose"](day, (1-ju) % 12)
            if not q["raw"]:
                counts["none"] += 1
                continue
            role = "贼" if q["thief"] else "克"
            if len(q["raw"]) == 1:
                stage = "one_position"
            elif len(q["choices"]) == 1:
                stage = "one_branch_repeated"
            elif len(q["eligible"]) == 1:
                stage = "one_after_parity"
                parity[key] = q["eligible"]
            else:
                stage = "multi_same" if q["same_positions"] else "multi_no_same"
                selected[key] = q
            counts[role+stage] += 1
    names = ["one_position", "one_branch_repeated", "one_after_parity", "multi_same", "multi_no_same"]
    assert [counts["贼"+k] for k in names] == [236, 18, 68, 45, 4]
    assert [counts["克"+k] for k in names] == [112, 15, 29, 30, 3]
    assert counts["none"] == 160 and sum(counts.values()) == 720
    assert len(parity) == 97 and parity["乙酉6"] == "亥"
    assert len(selected) == 82
    return dict(counts), selected


def by_order(choices, order):
    best = min(order.index(v["rank"]) for v in choices.values())
    return "".join(x for x, v in choices.items() if order.index(v["rank"]) == best)


def replay():
    counts, selected = census()
    assert list(selected) == [v[0] for v in OBS]
    forks = F["replay"]()
    assert forks == json.loads(F["DATA"].read_bytes())
    prev = {r["key"] for r in forks["rows"]}
    assert prev - selected.keys() == {"乙酉6"}
    assert len(prev & selected.keys()) == 26 and len(selected.keys()-prev) == 56
    index = (HERE.parent / "SESSION-2524-JINGWEI-RANK-FIRST-82-CANDIDATE-AUDIT-R1.json").read_bytes()
    assert sha256(index).hexdigest() == "4ebcc521468517f3e7d2d9cb2cc2e7f6c80b1238e1aa18a2585821f25c1a6651"
    archive = {r["day"]+str(r["column"]): r for r in json.loads(index)["rows"]}
    assert archive.keys() == selected.keys()
    previous = {r["key"]: r for r in F["PRIOR"]["replay"]()["rows"]}
    rows, sites, bands, sets = [], set(), Counter(), Counter()
    for key, page, j, g in OBS:
        day, ju = key[:2], int(key[2:])
        d = (1-ju) % 12
        loc = B["coord"](day, ju)
        assert loc["j"] == page
        pages = ["J"+str(loc["j_title"]), "G"+str(13+(loc["j_title"]-37)//4),
                 "J"+str(page), "G"+str(loc["g"])]
        sites.update(pages)
        assert len(j) == len(g) == 3 and g == M["chain"](g[0], d)
        assert all(a in ("□", b) for a, b in zip(j, g))
        if key in previous:
            assert (previous[key]["J"], previous[key]["G"]) == (j, g)
        q, old = selected[key], archive[key]
        pool = {x: q["choices"][x] for x in q["eligible"]}
        assert {(x, v["ground"], v["rank"], v["depth"]) for x, v in pool.items()} == {
            (a["u"], a["start"], "季仲孟"[a["rank"]-1], a["I"]) for a in old["all_candidates"]}
        r, h = q["by_rank"], q["by_depth"]
        assert set(r) == set(old["highest_rank_initials"])
        assert old["model"] == M["chain"](old["model"][0], d) and old["model"][0] in h
        # No text supplied for this rule. It is a countermodel for identifiability.
        non_end = {x: v for x, v in pool.items() if v["rank"] != "季"}
        top = max(v["depth"] for v in non_end.values())
        alt = "".join(x for x, v in non_end.items() if v["depth"] == top)
        assert alt == r
        sets[len(non_end)] += 1
        if len(r) > 1:
            assert set(r) == set(h)
            band = "both_tied"
        elif len(h) > 1:
            assert r in h
            band = "depth_tied"
        elif h == r:
            band = "same"
        else:
            assert pool[h]["rank"] == "季" and pool[r]["rank"] != "季"
            band = "opposite"
        bands[band] += 1
        rows.append(dict(key=key, location=loc, title_JG=[WIT[x] for x in pages[:2]],
                         plate_JG=[WIT[x] for x in pages[2:]], J=j, G=g,
                         old_text=old["observed"], model=old["model"], retained=pool,
                         rank=r, depth=h, without_ji_then_depth=alt, band=band,
                         all_unlike=not q["same_positions"], in_previous_27=key in prev))
    assert len(sites) == 100 and len({r["key"][:2] for r in rows}) == 40
    assert sum(r["key"] in previous for r in rows) == 32
    assert sets == {1: 55, 2: 27}
    assert bands == dict(same=44, opposite=23, depth_tied=12, both_tied=3)
    assert [v["key"] for v in rows if "□" in v["J"]] == ["辛卯9", "甲午7"]
    assert [v["key"] for v in rows if v["G"] != v["old_text"]] == ["甲午7"]
    assert [v["key"] for v in rows if v["G"][0] not in v["rank"]] == ["乙卯6"]
    assert [v["key"] for v in rows if len(v["rank"]) > 1] == ["戊辰6", "戊辰7", "戊戌7"]
    assert [v["key"] for v in rows if v["band"] == "opposite"] == [
        x["key"] for x in forks["rows"] if x["kind"] == "rank_vs_depth"]
    assert sum(v["G"][0] in v["depth"] for v in rows) == 58
    assert sum(v["all_unlike"] for v in rows) == 7
    assert all(not v["all_unlike"] for v in rows if v["band"] == "opposite")
    assert all(v["G"] == v["model"] for v in rows if not v["in_previous_27"])
    orders = {}
    for perm in permutations("孟仲季"):
        order = "".join(perm)
        choices = [by_order(v["retained"], order) for v in rows]
        orders[order] = dict(compatible=sum(v["G"][0] in x for v, x in zip(rows, choices)),
                             unique_match=sum(v["G"][0] == x for v, x in zip(rows, choices)))
    assert orders["孟仲季"] == {"compatible": 81, "unique_match": 78}
    # Check whether the countermodel relies on a particular path-count convention.
    alternatives = []
    for omit, end, unit in product((False, True), (False, True), ("each", "branch", "place")):
        changed = {}
        for key, q in selected.items():
            d = (1-int(key[2:])) % 12
            values = {x: F["harm"](x, d, bool(q["thief"]), omit, end, unit)[1]
                      for x in q["eligible"] if q["choices"][x]["rank"] != "季"}
            best = "".join(x for x, value in values.items() if value == max(values.values()))
            assert set(best) & set(q["by_rank"])
            if best != q["by_rank"]:
                changed[key] = dict(score=values, retained=best, rank=q["by_rank"])
        alternatives.append(dict(omit_start=omit, include_end=end, unit=unit, changed=changed))
    assert Counter(len(r["changed"]) for r in alternatives) == {0: 6, 2: 2, 3: 3, 5: 1}
    assert set().union(*(r["changed"] for r in alternatives)) == {"戊辰6", "戊辰7", "戊戌7", "甲午11", "甲辰11"}
    return dict(census=counts, rank_and_depth=dict(bands), orders=orders, variants=alternatives,
                witness_by_page={k: WIT[k] for k in sorted(sites)}, rows=rows)


if __name__ == "__main__":
    result = replay()
    assert result == json.loads(DATA.read_bytes())
    print("PASS 720 keys / 82 multi / 26 rechecked + 56 controls / 6 orders / 82 identical candidate sets")
