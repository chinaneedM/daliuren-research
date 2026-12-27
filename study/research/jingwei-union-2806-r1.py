"""Locate the 61-plate union in two digitizations. Keep uncertain glyphs in place."""
from pathlib import Path
import json
import runpy
from collections import Counter

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jingwei-union-2806-r1.json"
B = runpy.run_path(str(HERE / "jingwei-two-images-2805-r1.py"))
H = runpy.run_path(str(HERE / "jingwei-bridge-2776-r1.py"))
WIT = {
    "J40": 6007,
    "J41": 6008,
    "J42": 6009,
    "J46": 6046,
    "J47": 6047,
    "J48": 6010,
    "J49": 6011,
    "J52": 6048,
    "J58": 6049,
    "J60": 6014,
    "J70": 6018,
    "J71": 6019,
    "J72": 6050,
    "J76": 6051,
    "J78": 6052,
    "J80": 6053,
    "J82": 6054,
    "J88": 6055,
    "J90": 6056,
    "J92": 6057,
    "J93": 6058,
    "J94": 6022,
    "J95": 6023,
    "J96": 6059,
    "J97": 6060,
    "J100": 6061,
    "J101": 6062,
    "J102": 6063,
    "J106": 6064,
    "J107": 6065,
    "J108": 6066,
    "J109": 6067,
    "J110": 6068,
    "J111": 6069,
    "J112": 6070,
    "J113": 6071,
    "J114": 6024,
    "J115": 6025,
    "J118": 6072,
    "J120": 6073,
    "J121": 6074,
    "J122": 6075,
    "J123": 6076,
    "J126": 6026,
    "J130": 6077,
    "J134": 6028,
    "J136": 6078,
    "J142": 6079,
    "J143": 6080,
    "J144": 6081,
    "J146": 6082,
    "J147": 6083,
    "J148": 6084,
    "J156": 6085,
    "J158": 6086,
    "G13": 2808,
    "G14": 6032,
    "G15": 6033,
    "G16": 6034,
    "G18": 6036,
    "G21": 6039,
    "G22": 6040,
    "G23": 6087,
    "G24": 6088,
    "G25": 6089,
    "G26": 6090,
    "G27": 6041,
    "G28": 6091,
    "G29": 6092,
    "G30": 6093,
    "G31": 6094,
    "G32": 6042,
    "G33": 6095,
    "G34": 6096,
    "G35": 6043,
    "G36": 6097,
    "G37": 6044,
    "G39": 6098,
    "G40": 6099,
    "G42": 6045,
    "G43": 6100,
}
# Day/ju, J page, J/G printed transmissions, J/G positions in the 2776 diff order.
# These are separate reads. Do not expand a box from another image or from geometry.
OBS = [
    ("甲子10", 41, "申亥寅", "申亥寅", "子", "子"),
    ("乙丑1", 42, "辰丑戌", "辰丑戌", "", ""),
    ("乙丑3", 42, "亥酉未", "亥酉未", "子", "□"),
    ("丁卯1", 46, "卯子午", "卯子午", "", ""),
    ("丁卯3", 46, "丑亥酉", "丑亥酉", "", ""),
    ("丁卯9", 47, "未亥卯", "未亥卯", "", ""),
    ("丁卯12", 47, "辰巳午", "辰巳午", "", ""),
    ("戊辰7", 49, "巳亥巳", "巳亥巳", "", ""),
    ("庚午3", 52, "午辰寅", "午辰寅", "", ""),
    ("庚午5", 52, "戌午寅", "戌午寅", "", ""),
    ("癸酉4", 58, "午卯子", "午卯子", "", ""),
    ("癸酉6", 58, "卯戌巳", "卯戌巳", "", ""),
    ("甲戌6", 60, "子未寅", "子未寅", "", ""),
    ("己卯1", 70, "卯子午", "卯子午", "", ""),
    ("己卯3", 70, "丑亥酉", "丑亥酉", "", ""),
    ("己卯9", 71, "未亥卯", "未亥卯", "", ""),
    ("庚辰3", 72, "午辰寅", "午辰寅", "", ""),
    ("壬午1", 76, "亥午子", "亥午子", "午", "午"),
    ("癸未5", 78, "巳丑酉", "巳丑酉", "", ""),
    ("甲申5", 80, "戌午寅", "戌午寅", "", ""),
    ("乙酉4", 82, "丑戌未", "丑戌未", "丑", "丑"),
    ("乙酉6", 82, "午丑□", "午丑申", "", ""),
    ("戊子1", 88, "巳申寅", "巳申寅", "戊", "戊"),
    ("己丑2", 90, "子亥戌", "子亥戌", "己", "己"),
    ("己丑5", 90, "巳丑酉", "巳丑酉", "", ""),
    ("庚寅5", 92, "戌午寅", "戌午寅", "戌", "戌"),
    ("庚寅7", 93, "寅申寅", "寅申寅", "申寅", "申寅"),
    ("辛卯1", 94, "卯子午", "卯子午", "", ""),
    ("辛卯3", 94, "丑亥酉", "丑亥酉", "", ""),
    ("辛卯9", 95, "□亥卯", "未亥卯", "", ""),
    ("壬辰8", 97, "寅未子", "寅未子", "寅酉", "寅酉"),
    ("甲午3", 100, "戌申午", "戌申午", "", ""),
    ("甲午7", 101, "寅□寅", "寅申寅", "", ""),
    ("乙未4", 102, "丑戌未", "丑戌未", "辰", "辰"),
    ("丁酉4", 106, "午卯子", "午卯子", "丁", "丁"),
    ("丁酉8", 107, "未子巳", "未子巳", "丁", "丁"),
    ("戊戌3", 108, "丑亥酉", "丑亥酉", "卯", "卯"),
    ("戊戌7", 109, "巳亥巳", "巳亥巳", "戊", "戊"),
    ("己亥9", 111, "未亥卯", "未亥卯", "", ""),
    ("己亥12", 111, "丑寅卯", "丑寅卯", "", ""),
    ("庚子1", 112, "申寅巳", "申寅巳", "申", "申"),
    ("庚子8", 113, "巳戌卯", "巳戌卯", "巳", "巳"),
    ("辛丑9", 115, "酉丑巳", "酉丑巳", "寅", "寅"),
    ("癸卯3", 118, "丑亥酉", "丑亥酉", "", ""),
    ("甲辰3", 120, "戌申午", "戌申午", "", ""),
    ("甲辰5", 120, "戌午寅", "戌午寅", "", ""),
    ("甲辰7", 121, "寅申寅", "寅申寅", "甲", "甲"),
    ("甲辰8", 121, "寅未子", "寅未子", "", ""),
    ("乙巳8", 123, "寅未子", "寅未子", "寅酉", "□酉"),
    ("丁未2", 126, "卯午午", "卯午午", "午未午", "午未午"),
    ("己酉5", 130, "巳丑酉", "巳丑酉", "", ""),
    ("辛亥3", 134, "午辰寅", "午辰寅", "辛", "辛"),
    ("壬子5", 136, "未卯亥", "未卯亥", "未", "□"),
    ("乙卯3", 142, "丑亥酉", "丑亥酉", "", ""),
    ("乙卯6", 142, "戌巳子", "戌巳子", "", ""),
    ("乙卯9", 143, "未亥卯", "未亥卯", "", ""),
    ("丙辰2", 144, "卯寅丑", "卯寅丑", "辰", "辰"),
    ("丁巳8", 147, "巳戌卯", "巳戌卯", "巳", "巳"),
    ("戊午2", 148, "卯寅丑", "卯寅丑", "戊", "戊"),
    ("壬戌5", 156, "未卯亥", "未卯亥", "", ""),
    ("癸亥4", 158, "巳寅亥", "巳寅亥", "戌", "戌"),
]


def replay():
    hist = H["replay"]()
    assert hist == json.loads(H["FILE"].read_bytes())
    web = B["X"]["P"]["W"]["witnessed"]()
    earlier = {x["day"]+str(x["ju"]): x["J"] for x in B["replay"]()["diagrams"]}
    rows, blanks, groups, used = [], [], Counter(), set()
    for src, (name, p, j, g, lj, lg) in zip(hist["rows"], OBS, strict=True):
        day, ju, d = src["day"], src["ju"], src["d"]
        assert name == day+str(ju) and d == (1-ju) % 12
        pos = B["coord"](day, ju)
        assert pos["j"] == p
        gt = 13 + (pos["j_title"] - 37)//4
        scans = ["J"+str(pos["j_title"]), "G"+str(gt), "J"+str(p), "G"+str(pos["g"])]
        used.update(scans)
        printed = src["observed"]
        assert printed == web[day, d]["observed_trans"]
        assert len(j) == len(g) == 3 and set(g) <= set(H["B"])
        if name in earlier:
            assert earlier[name] == j == g
        for i, (a, b) in enumerate(zip(j, g)):
            if a == "□":
                blanks.append(name+"J"+"初中末"[i])
            else:
                assert a == b
        lesson = []
        top, bottom = H["geometry"](day, d)
        for code, a, b in zip(src["lesson_diffs"], lj, lg, strict=True):
            upper, col, text, sep, expected = code
            key = "observed_top" if upper == "上" else "observed_bottom"
            idx = int(col)-1
            assert text == web[day, d][key][idx] and sep == "/" and text != expected
            assert a == expected == (top if upper == "上" else bottom)[idx]
            if b == "□":
                blanks.append(name+"G"+code[:2])
            else:
                assert b == a
            lesson.append(dict(position=code[:2], lesson=4-idx, web=text, J=a, G=b, geometry=expected))
        model = src["model_2524"]
        if printed != g:
            assert src["group"] == "residual" and g == model
            result = "web_differs"
        elif g != model:
            result = src["group"]
        else:
            result = "same"
        groups[result] += 1
        rows.append(dict(key=name, location=pos, title_JG=[WIT[x] for x in scans[:2]],
                         plate_JG=[WIT[x] for x in scans[2:]], web=printed, J=j, G=g,
                         model_2524=model, group=result, lesson=lesson))
    assert used == set(WIT) and len(set(WIT.values())) == 81
    assert all(B["WIT"][k] == WIT[k] for k in used & set(B["WIT"]))
    assert len(rows) == len({x["key"] for x in rows}) == 61
    assert len({x["key"][:2] for x in rows}) == 38
    assert groups == dict(same=28, web_differs=6, crosswalk=24, residual=3)
    assert sum(bool(x["lesson"]) for x in rows) == 26
    assert sum(len(x["lesson"]) for x in rows) == 31
    assert set(blanks) == {"乙酉6J末", "辛卯9J初", "甲午7J中", "乙丑3G上3", "乙巳8G上3", "壬子5G上4"}
    changes = [x for x in rows if x["web"] != x["G"]]
    assert [r["key"] for r in changes] == ["乙丑1", "甲戌6", "壬辰8", "甲午7", "乙未4", "己亥12"]
    assert sum(a != b for r in changes for a, b in zip(r["web"], r["G"])) == 10
    assert [r["key"] for r in rows if r["group"] == "residual"] == ["戊辰7", "乙酉6", "戊戌7"]
    assert sum("□" not in x["J"] and x["J"] != x["model_2524"] for x in rows) == 25
    # The two secondary readings are never substituted into a main column.
    marks = {"乙酉6": "上加亥，末圈。连读可得亥午丑。", "乙卯6": "右侧另写午丑申。"}
    for name, alt in zip(marks, ("亥午丑", "午丑申")):
        r, = (r for r in rows if r["key"] == name)
        assert alt == r["model_2524"] != r["G"]
    return dict(witness_by_page=WIT, compared_with_G=dict(groups), uncertain=blanks,
                J_marks=marks, rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 38 titles / 61 pairs / 31 lesson loci / 6 different triples / 6 unreplaced glyphs")
