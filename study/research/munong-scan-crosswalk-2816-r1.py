"""Collate the 21 Munong entries in the 179-key population, including the six prior flags."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/munong-scan-crosswalk-2816-r1.json"
P = runpy.run_path(str(HERE / "jingwei-parity-2812-r1.py"))
C = runpy.run_path(str(HERE / "cuiyan-counts-2814-r1.py"))
F, M = P["F"], P["M"]
B, G, shift, chain = M["B"], M["G"], M["shift"], M["chain"]
WIT = {
    "C299": 6205, "C302": 6206, "C304": 6207, "C305": 6208, "C306": 6209,
    "C308": 6210, "C309": 6211, "C310": 6212, "C311": 6213, "C314": 6214,
    "C316": 6215, "C318": 6216, "C319": 6217, "C320": 6218, "C322": 6219,
    "C324": 6220, "C325": 6221, "C326": 6222, "C327": 6223, "C329": 6224,
    "C303": 6225, "F245": 6226, "F246": 6227, "F255": 6228, "F259": 6229,
    "Q14": 5697, "S6": 5707, "hefung": 5663, "libokang": 5673,
}
# Taipei PDF page and side, day/hour/general, lessons 1..4 (upper then lower), transmissions.
C_READ = """O01 299左 庚辰子戌 午辰寅子 庚午辰寅 午辰寅
O07 302左 己卯戌卯 子巳申丑 己子卯申 巳戌卯
O10 304右 己亥午亥 子巳辰酉 己子亥辰 巳戌卯
O12 305右 癸未申子 巳酉亥卯 癸巳未亥 酉丑巳
EX02 306右 庚子亥申 巳寅酉午 庚巳子酉 午卯子
P03 308左 乙酉辰酉 酉寅寅未 乙酉酉寅 未子巳
F02 309左 丙辰丑申 子未亥午 丙子辰亥 午丑申
F04 310左 丁巳酉辰 寅酉子未 丁寅巳子 酉辰亥
F05 311右 癸亥未辰 戌未申巳 癸戌亥申 巳寅亥
R03 314右 甲辰申戌 辰午午申 甲辰辰午 辰午申
N01 316右 壬寅卯寅 戌酉丑子 壬戌寅丑 子亥戌
C01 318右 乙亥丑未 戌辰巳亥 乙戌亥巳 巳亥巳
D02 319左 庚寅酉巳 辰子戌午 庚辰寅戌 戌午寅
D03 320右 辛未酉寅 卯申子巳 辛卯未子 巳戌卯
J01 322右 己酉巳戌 子巳寅未 己子酉寅 未子巳
J02 322左 戊寅卯酉 亥巳申寅 戊亥寅申 寅申寅
B03 324左 己亥午亥 子巳辰酉 己子亥辰 巳戌卯
G01 325右 甲戌戌亥 卯辰亥子 甲卯戌亥 辰巳午
W01 326左 戊辰亥巳 亥巳戌辰 戊亥辰戌 巳亥巳
W02 327右 乙酉寅酉 亥午辰亥 乙亥酉辰 亥午丑
S17-01 329左 丙子巳亥 亥巳午子 丙亥子午 午子午"""
# Additional collation of the flagged locations only. Do not fill unseen fields from C.
F_READ = {
    "O01": ["F245上右", "午辰寅"], "O07": ["F246下右", "巳戌卯"],
    "C01": ["F255上右", "巳亥巳"], "D02": ["F255下左", "戌午寅"],
    "W01": ["F259下右", "巳亥巳"], "W02": ["F259下左", "亥午丑"],
}


def offset(hour, general):
    return (B.index(general) - B.index(hour)) % 12


def plate(day, d):
    return day + str((-d) % 12 + 1)


def xun(day):
    start = (B.index(day[1]) - G.index(day[0])) % 12
    assert start % 2 == 0
    return {shift(B[start], i): g for i, g in enumerate(G)}


def weather(scans):
    # Hold the reported plate fixed when contrasting the two ten-day sequences.
    a, b = scans["W01"], scans["W02"]
    da, db = [offset(s["hour"], s["general"]) for s in (a, b)]
    assert (da, db) == (6, 7)
    assert shift("巳", da) == "亥" and shift("亥", da) == "巳"
    assert shift("辰", -da) == "戌"
    current = xun(a["day"])
    following = xun("甲" + shift(next(iter(current)), 10))
    assert list(current)[0] == "子" and list(following)[0] == "戌"
    pairs = ["".join(shift(x, -da) for x, g in m.items() if g in "丙丁")
             for m in (current, following)]
    assert pairs == ["申酉", "午未"]
    hidden = xun(b["day"])
    assert hidden["亥"] == "丁" and hidden["巳"] == "癸"
    seats = {x: shift(x, -db) for x in "亥辰子巳"}
    assert seats == dict(亥="辰", 辰="酉", 子="巳", 巳="戌")
    voids = ["".join(x for x in B if x not in m) for m in (current, hidden)]
    assert voids == ["戌亥", "午未"]
    alternatives = {}
    for i, s, d, token in (("W01", a, da, a["general"]), ("W02", b, db, "亥")):
        raw = F["choose"](s["day"], d)["raw"]
        options = [chain(x, d) for x in dict.fromkeys(raw)]
        assert len(options) == 2 and [t for t in options if t[0] == token] == [s["trans"]]
        alternatives[i] = dict(chains=options, text_initial=token)
    wrong = [d for d in range(12) if chain("亥", d) == "亥子丑"]
    assert wrong == [1] and shift(b["hour"], 1) == "卯"
    assert M["analyze"](b["day"], 1)[0] != b["uppers"]
    assert chain("亥", db) == b["trans"] == "亥午丑"
    return dict(丙丁地位=pairs, 乙酉地位=seats, 乙酉旬遁=hidden, 旬空=voids,
                tests=alternatives, 亥子丑可行盘差=wrong,
                readings={"Q14/hefung/libokang": ["仙相", "保日", "亥子丑"],
                          "C/F": ["丙丁", "何日", "亥午丑"], "S6": ["丙丁", None, "亥午丑"]})


def replay():
    prior = json.loads((DATA.parent / "cuiyan-munong-corpus-2739-r1.json").read_bytes())
    records = [dict(zip(prior["fields"], t.split("|"), strict=True)) for t in prior["rows_text"].splitlines()]
    assert len(records) == len({s["id"] for s in records}) == 61
    p, c = P["replay"](), C["replay"]()
    assert p == json.loads(P["DATA"].read_bytes()) and c == json.loads(C["DATA"].read_bytes())
    plates = {r["key"]: r for r in p["rows"]}
    assert len(plates) == 179
    scans = {}
    for line in C_READ.splitlines():
        i, page, title, u, l, t = line.split()
        assert i not in scans and len(title) == 4
        scans[i] = dict(page=page, witness=WIT["C"+page[:-1]], day=title[:2], hour=title[2],
                        general=title[3], uppers=u, lowers=l, trans=t)
    flags = set(prior["strict_four_fail"]) | {r[0] for r in prior["Q_trans_fail"]}
    assert flags == set(F_READ) <= scans.keys()
    changes, raw_matches, rows, keys = {}, [], [], {}
    for old in records:
        i, day = old["id"], old["day"]
        # Selection uses all four old upper fields, before consulting any initial transmission.
        offsets = [d for d in range(12) if M["analyze"](day, d)[0] == old["uppers"]]
        assert len(offsets) == 1
        d = offsets[0]
        key = plate(day, d)
        keys[i] = key
        if plate(day, offset(old["hour"], old["general"])) in plates:
            raw_matches.append(i)
        assert (key in plates) == (i in scans)
        if i not in scans:
            continue
        s, jw = scans[i], plates[key]
        diff = {k: [old[k], s[k]] for k in ("day", "hour", "general", "uppers", "lowers", "trans")
                if old[k] != s[k]}
        if diff:
            changes[i] = diff
        assert offset(s["hour"], s["general"]) == d
        q = F["choose"](day, d)
        assert (s["uppers"], s["lowers"]) == (q["upper"], q["lower"])
        t = s["trans"]
        assert t == chain(t[0], d) and t[0] in q["raw"]
        if i in flags:
            assert F_READ[i][1] == t
        assert q["by_rank"] == jw["parity_first"] and q["by_depth"] == jw["depth_after_parity"]
        rows.append(dict(id=i, key=key, offset=d, scan=s, calculation=q,
                         jingwei=jw["observed"], plate_JG=jw["plate_JG"], rank_first=jw["rank_first"]))
    assert changes == {"O07": {"general": ["戌", "卯"]}, "C01": {"lowers": ["辰戌亥巳", "乙戌亥巳"]},
                       "W02": {"trans": ["亥子丑", "亥午丑"]}}
    assert shift(scans["O07"]["hour"], 5) == scans["O07"]["general"] == "卯"
    assert scans["C01"]["lowers"][0] == "乙" and M["HOME"]["乙"] == "辰"
    assert scans["O07"]["general"] == next(r for r in records if r["id"] == "O07")["S_general_variant"]
    assert scans["W02"]["trans"] == next(r for r in records if r["id"] == "W02")["S_trans_variant"]
    assert set(raw_matches) == set(scans) - {"O07"}
    assert len(rows) == len(scans) == 21 and len(set(keys.values())) == 59
    unique = {r["key"]: r for r in rows}
    assert len(unique) == 20 and [r["id"] for r in rows if r["key"] == "己亥8"] == ["O10", "B03"]
    assert scans["O10"]["trans"] == scans["B03"]["trans"]
    assert {r["id"] for r in rows if len(r["calculation"]["eligible"]) > 1} == {
        "O01", "O12", "F04", "R03", "D02", "D03", "J01", "W01"}
    methods = {
        "parity_first": lambda r: r["calculation"]["by_rank"],
        "rank_first": lambda r: r["rank_first"],
        "depth_after_parity": lambda r: r["calculation"]["by_depth"],
        "jingwei_main": lambda r: r["jingwei"],
    }
    scores = {}
    for name, get in methods.items():
        misses = [r["id"] for r in rows if r["scan"]["trans"][0] not in get(r)]
        ties = [r["id"] for r in rows if len(get(r)) > 1]
        scores[name] = dict(excluded=misses, multiple=ties,
                            compatible_cases=len(rows)-len(misses),
                            compatible_keys=sum(r["scan"]["trans"][0] in get(r) for r in unique.values()))
    assert scores["parity_first"]["excluded"] == [] and scores["parity_first"]["multiple"] == ["W01"]
    assert scores["rank_first"]["excluded"] == ["EX02", "N01", "W02", "S17-01"]
    assert scores["depth_after_parity"]["excluded"] == ["O01", "D02"]
    assert scores["jingwei_main"]["excluded"] == ["W02"]
    # Test old outputs against plate-dependent transmission paths only for this intersection.
    legacy = {i: t for i, _, t in prior["Q_trans_fail"]}
    assert {i: scans[i]["trans"] for i in legacy} == {
        "O01": "午辰寅", "O07": "巳戌卯", "D02": "戌午寅", "W01": "巳亥巳", "W02": "亥午丑"}
    remaining = [i for i, _, t in prior["variant_trans_fail"] if scans[i]["trans"] != t]
    assert remaining == ["O01", "D02", "W01"]
    assert all(chain(legacy[i][0], offset(scans[i]["hour"], scans[i]["general"])) == legacy[i]
               and legacy[i][0] != scans[i]["trans"][0] for i in remaining)
    candidates = c["hypothetical_single_changes"]
    touched = [t for t in candidates if t["key"] in unique]
    assert {r["key"] for r in touched} == {"甲辰11", "丁巳6", "己酉8"}
    assert all(unique[r["key"]]["scan"]["trans"][0] == r["instead_of"] for r in touched)
    assert [r["key"] for r in c["examples"] if r["key"] in unique] == ["癸未9"]
    assert unique["癸未9"]["scan"]["trans"] == c["examples"][0]["seq"]
    return dict(witnesses=WIT, keys_from_uppers=keys, raw_title_matches=raw_matches,
                flags=sorted(flags), second_copy=F_READ, differences=changes,
                legacy_on_variant=remaining, scores=scores, touched=touched,
                weather=weather(scans), rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 61 -> 21 entries / 20 keys / 6 flagged / 3 fields / 3 choices / 2 weather plates")
