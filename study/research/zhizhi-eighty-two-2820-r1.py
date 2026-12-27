"""Compare 417 plate initials with Jingwei, without imputing missing glyphs."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/zhizhi-eighty-two-2820-r1.json"
Z = runpy.run_path(str(HERE / "zhizhi-middle-seat-2819-r1.py"))
A, F, M = Z["A"], Z["F"], Z["M"]
C = A["C"]
# Page order in the fixed 82-key sample, not every page of the book.
PAGES = [68, 84, 87, 88, 97, 99, 102, 103, 104, 105, 106,
         109, 110, 115, 120, 121, 123, 126, 130, 133, 139, 156,
         157, 159, 162, 163, 166, 169, 181, 183, 186, 187, 190,
         205, 217, 219, 222, 223, 226, 228, 231, 243, 246, 248,
         250, 266, 277, 279, 280, 282, 284, 286, 300, 301, 303,
         306, 307, 308, 310, 331, 337, 338, 345, 349, 352, 355,
         363, 372, 375, 385, 410, 415, 416, 421, 423, 424]
WIT = {**Z["WIT"], **{"Z"+str(p): i for i, p in enumerate(PAGES, 6298)},
       "C119": 6374, "S2": 5705, "SDZJ0728_GengYin11": 6375, "Pan5": 3774}
READ = """甲子7 68上 寅申寅
丁卯3 84上 丑亥酉
丁卯9 87上 未亥卯
丁卯12 88下 辰巳午
戊辰6 91下 子未寅
戊辰7 92上 亥巳亥
己巳6 97下 酉辰亥
己巳9 99上 酉丑巳
庚午3 102上 午辰寅
庚午5 103上 戌午寅
庚午7 104上 寅申寅
庚午9 105上 辰申子
庚午11 106上 申戌子
辛未6 109下 酉辰亥
辛未8 110下 巳戌卯
壬申6 115下 午丑申
癸酉4 120下 午卯子
癸酉6 121下 卯戌巳
癸酉9 123上 酉丑巳
甲戌3 126上 午辰寅
甲戌11 130上 辰午申
乙亥5 133上 未卯亥
丙子6 139下 子未寅
己卯3 156上 丑亥酉
己卯5 157上 未卯亥
己卯9 159上 未亥卯
庚辰3 162上 午辰寅
庚辰6 163下 午丑申
庚辰11 166上 申戌子
辛巳6 169下 未寅酉
癸未5 181上 巳丑酉
癸未9 183上 酉丑巳
甲申3 186上 午辰寅
甲申5 187上 戌午寅
甲申11 190上 辰午申
丁亥5 205上 卯亥未
戊子4 210下 寅亥申
己丑5 217上 巳丑酉
己丑9 219上 酉丑巳
庚寅3 222上 午辰寅
庚寅5 223上 戌午寅
庚寅11 226上 □□□
辛卯3 228上 亥酉未
辛卯9 231上 未亥卯
癸巳9 243上 酉丑巳
甲午3 246上 戌申午
甲午7 248上 寅申寅
甲午11 250上 辰午申
丁酉8 266下 未子巳
戊戌7 272上 巳亥巳
己亥5 277上 未卯亥
己亥9 279上 未亥卯
己亥11 280上 丑卯巳
庚子3 282上 午辰寅
庚子7 284上 寅申寅
庚子11 286上 辰午申
癸卯3 300上 丑□酉
癸卯5 301上 未卯亥
癸卯9 303上 酉丑巳
甲辰3 306上 □□□
甲辰5 307上 戌午寅
甲辰8 308下 寅未子
甲辰11 310上 辰午申
戊申6 331下 子未寅
己酉5 337上 巳丑酉
己酉8 338下 未子巳
庚戌9 345上 辰申子
辛亥5 349上 未卯亥
辛亥11 352上 丑卯巳
壬子5 355上 未卯亥
癸丑9 363上 酉丑巳
乙卯3 372上 丑亥酉
乙卯6 373下 午丑申
乙卯9 375上 未亥卯
乙卯10 375下 酉子卯
丁巳6 385下 酉辰亥
辛酉8 410下 未子巳
壬戌5 415上 未卯亥
壬戌8 416下 辰酉寅
癸亥5 421上 未卯亥
癸亥9 423上 酉丑巳
癸亥11 424上 丑卯巳"""


def compare_groups(rows, plates):
    groups = defaultdict(dict)
    for k, row in rows.items():
        if row["first"] is not None:
            # Same candidates including positions, seats, ranks and the whole counting path.
            groups[json.dumps(plates[k]["retained"], sort_keys=True)][k] = row["first"]
    splits = [v for v in groups.values() if len(set(v.values())) > 1]
    assert {frozenset(r) for r in splits} == {
        frozenset(["戊辰7", "戊戌7"]),
        frozenset(g+"卯3" for g in "乙丁己辛癸"),
        frozenset(g+"亥5" for g in "乙丁辛"),
    }
    return splits


def controls(rows, plates):
    out = {}
    for tail, obs in [("卯3", "丑丑丑亥丑"), ("亥5", "未卯未未未")]:
        assert "".join(rows[g+tail]["first"] for g in "乙丁己辛癸") == obs
        for g in "乙丁己辛癸":
            k = g+tail
            q = F["choose"](k[:2], rows[k]["offset"])
            out[k] = dict(upper=q["upper"], lower=q["lower"], thief=q["thief"],
                          attack=q["attack"], eligible=q["eligible"], first=rows[k]["first"])
    assert out["己亥5"]["upper"] == out["丁亥5"]["upper"] == "卯亥未卯"
    assert [out[k]["attack"] for k in ("丁亥5", "己亥5")] == ["34", "134"]
    for k in ("丁亥5", "己亥5"):
        assert {x: c["depth"] for x, c in plates[k]["retained"].items()} == {"未": 4, "卯": 4}
    assert [plates[k]["retained"]["卯"]["positions"] for k in ("丁亥5", "己亥5")] == [[4], [1, 4]]
    assert out["辛卯3"]["attack"] == "2" and out["辛卯3"]["thief"] == "34"
    assert A["xun"]("辛卯")["亥"] == "丁"
    for k, first in [("辛卯3", "亥"), ("辛卯9", "未")]:
        assert plates[k]["depth"] == "亥" and rows[k]["first"] == first
        assert plates[k]["retained"]["亥"]["rank"] == "季"
    assert rows["辛卯9"]["Z"][1] == "亥"
    return out


def other_readings(rows, plates):
    # Never add an alternative reading to the denominator a second time.
    notes = {}
    for k, x, seq in [("甲辰5", "子", "子申辰"), ("丁亥5", "未", "未卯亥")]:
        assert x in plates[k]["retained"] and rows[k]["first"] != x
        assert M["chain"](x, rows[k]["offset"]) == seq
        notes[k] = dict(mentioned_initial=x, calculated=seq)
    assert rows["庚寅11"]["upper"] == "戌子辰午"
    assert rows["庚寅11"]["compatible"] == ["子寅辰", "辰午申"]
    assert "戌申午" in rows["甲辰3"]["compatible"]
    assert M["chain"]("戌", rows["甲辰3"]["offset"])[1:] == "申午"
    assert rows["辛卯3"]["upper"][0] == "申" and rows["辛卯3"]["G"] == "丑亥酉"
    return dict(Z_notes=notes, other_plates={"庚寅11": {"id": WIT["SDZJ0728_GengYin11"], "seq": "辰午申"}},
                prose={"甲辰3": {"id": WIT["Pan5"], "middle_last": "申午", "calculated": "戌申午"}},
                cuiyan={"辛卯3": {"C119_begins": "丑", "S2_670": "丑亥酉"}})


def replay():
    old = Z["replay"]()
    assert old == json.loads(Z["DATA"].read_bytes())
    plates = {p["key"]: p for p in json.loads(C["A"]["DATA"].read_bytes())["rows"]}
    counts = json.loads(C["DATA"].read_bytes())
    rows, labels = {}, Counter()
    diff, off_rank, off_depth, ding = [], [], [], {}
    for line in READ.splitlines():
        k, site, t = line.split()
        page, half = int(site[:-1]), site[-1]
        assert Z["address"](k) == [page, half] and k not in rows and len(t) == 3
        if k in old["rows"]:
            assert old["rows"][k]["Z"] == t
        d = (1-int(k[2:])) % 12
        p = plates[k]
        q = F["choose"](k[:2], d)
        assert {x: q["choices"][x] for x in q["eligible"]} == p["retained"]
        possible = [M["chain"](x, d) for x in q["eligible"]]
        ok = [s for s in possible if all(u in ("□", v) for u, v in zip(t, s, strict=True))]
        assert ok, k
        x = None if t[0] == "□" else t[0]
        cat = None
        if x:
            assert len(ok) == 1
            cat = C["label"](p, x)
            labels[cat] += 1
            if x != p["G"][0]:
                diff.append(k)
            if x not in q["by_rank"]:
                off_rank.append(k)
            if x not in q["by_depth"]:
                off_depth.append(k)
            for b in q["eligible"]:
                if A["xun"](k[:2]).get(b) == "丁":
                    ding[k] = dict(candidate=b, selected=x == b)
        rows[k] = dict(page=page, half=half, witness=WIT["Z"+str(page)], Z=t, first=x,
                       offset=d, upper=q["upper"], compatible=ok, projected=cat,
                       J=p["J"], G=p["G"], plate_JG=p["plate_JG"], retained=p["retained"])
    assert rows.keys() == plates.keys() and len(rows) == 82
    assert len(set(r["page"] for r in rows.values())) == 81
    assert sorted(set(r["page"] for r in rows.values()) - {91, 92, 210, 272, 373}) == PAGES
    assert [k for k, r in rows.items() if "□" in r["Z"]] == ["庚寅11", "癸卯3", "甲辰3"]
    assert rows["癸卯3"]["compatible"] == ["丑亥酉"]
    assert labels == {"见机": 52, "察微": 23, "复等": 3, "季": 2}
    assert diff == ["戊辰7", "丁亥5", "辛卯3", "乙卯6"]
    assert off_rank == ["丁亥5", "辛卯3"] and len(off_depth) == 21
    assert not set(off_rank).intersection(off_depth)
    assert len(ding) == 12 and sum(v["selected"] for v in ding.values()) == 7
    keys = [r["key"] for r in counts["hypothetical_single_changes"]]
    assert len(set(keys)) == 24 and all(rows[k]["projected"] == "见机" for k in keys)
    same = sum(r["Z"] == r["G"] for r in rows.values() if "□" not in r["Z"])
    assert same == 75
    return dict(witnesses=WIT, full_match_G=same, initial_count=sum(labels.values()),
                projected=dict(labels), different_G=diff, outside_rank=off_rank,
                outside_depth=off_depth, all_meng=keys, ding=ding, splits=compare_groups(rows, plates),
                controls=controls(rows, plates), other=other_readings(rows, plates), rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS Z417 82 sites / 80 initials / 79 triplets / 4 different from G / 24 Meng / 3 splits")
