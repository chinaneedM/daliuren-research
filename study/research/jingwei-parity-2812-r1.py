"""Test ordering of parity and ground priority on the complete multi-branch population."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jingwei-parity-2812-r1.json"
A = runpy.run_path(str(HERE / "jingwei-eighty-two-2810-r1.py"))
F, M = A["F"], A["M"]
WIT = {
    "J40": 6007, "J41": 6008, "J42": 6009, "J44": 6156, "J45": 6157, "J50": 6123,
    "J51": 6124, "J52": 6048, "J53": 6125, "J54": 6012, "J55": 6013, "J56": 6126,
    "J57": 6158, "J58": 6049, "J59": 6127, "J60": 6014, "J61": 6015, "J62": 6128,
    "J63": 6159, "J64": 6129, "J65": 6160, "J68": 6016, "J69": 6017, "J70": 6018,
    "J71": 6019, "J74": 6020, "J75": 6021, "J76": 6051, "J77": 6161, "J78": 6052,
    "J79": 6131, "J80": 6053, "J81": 6132, "J82": 6054, "J83": 6162, "J84": 6163,
    "J85": 6164, "J88": 6055, "J89": 6165, "J90": 6056, "J91": 6134, "J92": 6057,
    "J93": 6058, "J94": 6022, "J96": 6059, "J100": 6061, "J101": 6062, "J102": 6063,
    "J103": 6166, "J104": 6167, "J105": 6168, "J106": 6064, "J107": 6065, "J108": 6066,
    "J109": 6067, "J110": 6068, "J111": 6069, "J112": 6070, "J113": 6071, "J114": 6024,
    "J115": 6025, "J116": 6169, "J117": 6170, "J118": 6072, "J120": 6073, "J122": 6075,
    "J123": 6076, "J124": 6171, "J125": 6172, "J126": 6026, "J127": 6027, "J128": 6138,
    "J129": 6173, "J132": 6140, "J133": 6141, "J134": 6028, "J135": 6029, "J136": 6078,
    "J137": 6174, "J140": 6175, "J141": 6176, "J142": 6079, "J143": 6080, "J144": 6081,
    "J148": 6084, "J149": 6177, "J150": 6178, "J151": 6179, "J152": 6180, "J154": 6030,
    "J158": 6086, "G13": 2808, "G14": 6032, "G15": 6033, "G16": 6034, "G17": 6035,
    "G18": 6036, "G19": 6037, "G20": 6038, "G21": 6039, "G22": 6040, "G23": 6087,
    "G24": 6088, "G25": 6089, "G26": 6090, "G27": 6041, "G28": 6091, "G29": 6092,
    "G30": 6093, "G31": 6094, "G32": 6042, "G33": 6095, "G34": 6096, "G35": 6043,
    "G36": 6097, "G37": 6044, "G38": 6144, "G39": 6098, "G40": 6099, "G41": 6181,
    "G42": 6045, "G43": 6100,
}
# Day and ju, page, first character of J and G. Do not fill a gap from the other copy.
READ = [
    ("甲子2", 40, "子", "子"),
    ("甲子6", 40, "寅", "□"),
    ("甲子8", 41, "子", "子"),
    ("乙丑6", 42, "卯", "卯"),
    ("丙寅2", 44, "子", "子"),
    ("丙寅6", 44, "子", "子"),
    ("丙寅7", 45, "寅", "寅"),
    ("丙寅8", 45, "子", "子"),
    ("己巳8", 51, "巳", "巳"),
    ("庚午6", 52, "戌", "戌"),
    ("庚午8", 53, "辰", "辰"),
    ("辛未5", 54, "卯", "卯"),
    ("辛未9", 55, "亥", "亥"),
    ("壬申7", 57, "寅", "寅"),
    ("癸酉8", 59, "未", "未"),
    ("甲戌2", 60, "子", "子"),
    ("甲戌6", 60, "子", "子"),
    ("甲戌8", 61, "子", "子"),
    ("甲戌12", 61, "辰", "辰"),
    ("乙亥7", 63, "巳", "巳"),
    ("丙子2", 64, "戌", "戌"),
    ("丙子7", 65, "午", "午"),
    ("丙子12", 65, "寅", "寅"),
    ("戊寅2", 68, "子", "子"),
    ("戊寅7", 69, "寅", "寅"),
    ("戊寅8", 69, "子", "子"),
    ("己卯8", 71, "巳", "巳"),
    ("辛巳9", 75, "酉", "酉"),
    ("壬午7", 77, "午", "午"),
    ("壬午8", 77, "辰", "辰"),
    ("癸未8", 79, "巳", "巳"),
    ("甲申2", 80, "子", "子"),
    ("甲申6", 80, "戌", "戌"),
    ("甲申8", 81, "子", "子"),
    ("乙酉6", 82, "午", "午"),
    ("乙酉7", 83, "卯", "卯"),
    ("乙酉8", 83, "未", "未"),
    ("丙戌6", 84, "子", "子"),
    ("丙戌8", 85, "申", "申"),
    ("戊子2", 88, "戌", "戌"),
    ("戊子7", 89, "□", "午"),
    ("戊子12", 89, "寅", "寅"),
    ("己丑8", 91, "巳", "巳"),
    ("庚寅2", 92, "子", "子"),
    ("庚寅6", 92, "戌", "戌"),
    ("庚寅8", 93, "子", "子"),
    ("辛卯5", 94, "未", "未"),
    ("壬辰2", 96, "戌", "戌"),
    ("壬辰6", 96, "午", "午"),
    ("甲午2", 100, "子", "子"),
    ("甲午8", 101, "子", "子"),
    ("甲午10", 101, "申", "申"),
    ("乙未8", 103, "巳", "巳"),
    ("丙申6", 104, "戌", "戌"),
    ("丙申7", 105, "寅", "寅"),
    ("丁酉12", 107, "亥", "亥"),
    ("戊戌8", 109, "申", "申"),
    ("己亥8", 111, "巳", "巳"),
    ("庚子4", 112, "午", "午"),
    ("庚子6", 112, "戌", "戌"),
    ("庚子12", 113, "寅", "寅"),
    ("辛丑5", 114, "巳", "巳"),
    ("辛丑9", 115, "酉", "酉"),
    ("壬寅2", 116, "子", "子"),
    ("壬寅7", 117, "寅", "寅"),
    ("壬寅8", 117, "子", "子"),
    ("癸卯6", 118, "卯", "卯"),
    ("甲辰2", 120, "子", "子"),
    ("甲辰6", 120, "午", "午"),
    ("乙巳7", 123, "巳", "巳"),
    ("乙巳10", 123, "未", "未"),
    ("丙午6", 124, "子", "子"),
    ("丙午7", 125, "午", "午"),
    ("丙午8", 125, "辰", "辰"),
    ("丙午10", 125, "申", "申"),
    ("丁未6", 126, "酉", "酉"),
    ("丁未8", 127, "巳", "巳"),
    ("戊申4", 128, "寅", "寅"),
    ("戊申7", 129, "寅", "寅"),
    ("庚戌6", 132, "戌", "戌"),
    ("庚戌8", 133, "申", "申"),
    ("辛亥9", 135, "未", "未"),
    ("壬子4", 136, "午", "午"),
    ("壬子7", 137, "□", "午"),
    ("壬子12", 137, "寅", "寅"),
    ("甲寅2", 140, "子", "子"),
    ("甲寅8", 141, "子", "子"),
    ("乙卯7", 143, "卯", "卯"),
    ("丙辰6", 144, "午", "午"),
    ("戊午7", 149, "午", "午"),
    ("戊午8", 149, "辰", "辰"),
    ("己未6", 150, "酉", "酉"),
    ("己未8", 151, "巳", "巳"),
    ("庚申6", 152, "戌", "戌"),
    ("辛酉5", 154, "巳", "巳"),
    ("癸亥4", 158, "巳", "巳"),
    ("癸亥6", 158, "卯", "卯"),
]


def pick(day, branches, ranks, order, parity_first):
    def parity(pool):
        return "".join(x for x in pool if (M["B"].index(x)-M["G"].index(day[0])) % 2 == 0) or pool

    def rank(pool):
        i = min(order.index(ranks[x]) for x in pool)
        return "".join(x for x in pool if order.index(ranks[x]) == i)

    return rank(parity(branches)) if parity_first else parity(rank(branches))


def ledger():
    previous = A["replay"]()
    assert previous == json.loads(A["DATA"].read_bytes())
    multi = {r["key"]: r for r in previous["rows"]}
    recent = {key: (p, j, g) for key, p, j, g in READ}
    assert len(recent) == len(READ) == 97 and not recent.keys() & multi.keys()
    book = {r["key"]: r for r in F["PRIOR"]["replay"]()["rows"]}
    sites = set()
    for i in range(60):
        day = M["G"][i % 10]+M["B"][i % 12]
        for ju in range(1, 13):
            key = day+str(ju)
            q = F["choose"](day, (1-ju) % 12)
            pool = "".join(dict.fromkeys(q["raw"]))
            if len(pool) < 2:
                assert key not in recent and key not in multi
                continue
            single = len(q["eligible"]) == 1
            assert (key in recent) == single and (key in multi) != single
            loc = A["B"]["coord"](day, ju)
            if single:
                p, j, g = recent[key]
                assert p == loc["j"] and len(j) == len(g) == 1
                title = loc["j_title"]
                pages = [f"J{title}", f"G{13+(title-37)//4}", f"J{p}", "G"+str(loc["g"])]
                sites.update(pages)
                ids = [WIT[k] for k in pages]
                if key in book:
                    t = book[key]
                    assert [t["J"][0], t["G"][0]] == [j, g] and ids == t["title_JG"]+t["plate_JG"]
            else:
                t = multi[key]
                assert t["location"] == loc and t["rank"] == q["by_rank"]
                j, g = t["J"][0], t["G"][0]
                ids = t["title_JG"]+t["plate_JG"]
            observed, = set((j, g))-{"□"}
            assert observed in pool
            ground = {x: M["shift"](x, ju-1) for x in pool}
            ranks = {x: next(name for name, group in zip("孟仲季", ("寅巳申亥", "子卯午酉", "丑辰未戌"))
                             if spot in group) for x, spot in ground.items()}
            assert all((a["ground"], a["rank"]) == (ground[x], ranks[x]) for x, a in q["choices"].items())
            first, other = [pick(day, pool, ranks, "孟仲季", mode) for mode in (True, False)]
            assert first == q["by_rank"]
            yield dict(key=key, location=loc, title_JG=ids[:2], plate_JG=ids[2:], J=j, G=g,
                       observed=observed, positions=q["thief"] or q["attack"], layer="贼" if q["thief"] else "克",
                       raw=q["raw"], ground=ground, ranks=ranks, eligible=q["eligible"],
                       parity_first=first, rank_first=other, depth_after_parity=q["by_depth"])
    assert sites == WIT.keys() and len(sites) == len(set(WIT.values())) == 122


def score(rows, choices):
    return [sum(r["observed"] in x for r, x in zip(rows, choices, strict=True)),
            sum(r["observed"] == x for r, x in zip(rows, choices, strict=True))]


def replay():
    rows = list(ledger())
    single = [r for r in rows if len(r["eligible"]) == 1]
    multi = [r for r in rows if len(r["eligible"]) > 1]
    assert [r["key"] for r in single] == [v[0] for v in READ]
    assert (len(rows), len(single), len(multi)) == (179, 97, 82)
    assert len(set(r["key"][:2] for r in single)) == 50
    assert [r["key"] for r in single if r["J"] == "□"] == ["戊子7", "壬子7"]
    assert [r["key"] for r in single if r["G"] == "□"] == ["甲子6"]
    assert Counter(r["layer"] for r in single) == {"贼": 68, "克": 29}
    diff = [r for r in rows if set(r["parity_first"]) != set(r["rank_first"])]
    assert len(diff) == 43 and all(not set(r["parity_first"]) & set(r["rank_first"]) for r in diff)
    assert [r["key"] for r in diff if len(r["eligible"]) > 1] == ["辛巳6", "甲辰8"]
    assert [r["key"] for r in diff if len(r["rank_first"]) > 1] == ["戊子7", "戊午7"]
    assert [r["key"] for r in diff if r["observed"] in r["rank_first"]] == ["乙酉6"]
    assert [r["key"] for r in rows if r["observed"] not in r["parity_first"]] == ["乙酉6", "乙卯6"]
    scores = {}
    for name, group in [("97", single), ("82", multi), ("all", rows), ("disagree", diff)]:
        scores[name] = {k: score(group, [r[k] for r in group])
                        for k in ("parity_first", "rank_first", "depth_after_parity")}
    assert scores["all"] == dict(parity_first=[177, 174], rank_first=[136, 133], depth_after_parity=[154, 139])
    assert scores["disagree"]["parity_first"] == [42, 42] and scores["disagree"]["rank_first"] == [1, 1]
    alternatives = {}
    for seq in permutations("孟仲季"):
        order = "".join(seq)
        alternatives[order] = {
            method: score(rows, [pick(r["key"][:2], "".join(r["ground"]), r["ranks"], order, mode)
                                 for r in rows])
            for method, mode in [("parity_first", True), ("rank_first", False)]}
    assert all(alternatives["孟仲季"][k] == scores["all"][k] for k in alternatives["孟仲季"])
    assert Counter(len(r["ground"]) for r in rows) == {2: 146, 3: 28, 4: 5}
    assert len(set(i for r in rows for i in r["title_JG"]+r["plate_JG"])) == 143
    assert [r["key"] for r in diff if r["key"][0] == "乙"] == ["乙酉6", "乙巳10"]
    forks = {r["key"]: r["kind"] for r in json.loads(F["DATA"].read_bytes())["rows"]}
    assert len(forks) == 27 and set(forks) <= {r["key"] for r in rows}
    assert {r["key"] for r in rows if r["observed"] not in r["depth_after_parity"]} == {
        k for k, kind in forks.items() if kind != "both_tie"}
    sensitivity = {}
    for name, subset in [
        ("J_readable", [r for r in rows if r["J"] != "□"]),
        ("G_readable", [r for r in rows if r["G"] != "□"]),
        ("both_readable", [r for r in rows if r["J"] == r["G"]]),
        ("outside_27", [r for r in rows if r["key"] not in forks]),
        ("exclude_ju_7", [r for r in rows if r["key"][2:] != "7"]),
    ]:
        sensitivity[name] = dict(n=len(subset), **{
            k: score(subset, [r[k] for r in subset]) for k in scores["all"]})
    assert sensitivity["both_readable"] == dict(n=175, parity_first=[173, 170],
                                                rank_first=[135, 132], depth_after_parity=[151, 136])
    assert sensitivity["exclude_ju_7"]["parity_first"] == [155, 154]
    return dict(sensitivity=sensitivity, score_order=["compatible", "unique_match"], scores=scores, orders=alternatives,
                witnesses_for_97=WIT, rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 720 -> 97 + 82 / 179 primary readings / 43 disjoint choices / 12 orders")
