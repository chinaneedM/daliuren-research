"""Concordance of one literal pattern, keeping the caption and the first branch independent."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/licheng-overlays-2795-r1.json"
L = runpy.run_path(str(HERE / "licheng-bubei-2791-r1.py"))
M = L["Z"]["M"]
W = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))
VOLS = json.loads(L["DATA"].read_bytes())["volumes"]
PATTERN = re.compile("發用([" + M["B"] + "])加(.)")
SCANS = {
    "丙寅7": [481, 53, 5911],
    "丁卯5": [481, 55, 5882],
    "丁卯11": [481, 56, 5730],
    "癸酉9": [481, 72, 5652],
    "甲戌3": [481, 74, 5912],
    "甲戌12": [481, 76, 3472],
    "乙亥4": [481, 77, 5913],
    "壬午7": [481, 97, 5805],
    "壬辰11": [481, 126, 5914],
    "辛丑7": [482, 23, 5781],
    "癸卯10": [482, 29, 5888],
    "己未4": [482, 73, 5915],
    "丁丑7": [481, 83, 5889],
    "己卯2": [481, 88, 5732],
    "壬辰8": [481, 125, 5774],
    "甲午7": [482, 3, 5775],
    "乙卯6": [482, 62, 5749],
    "己未8": [482, 73, 5915],
}


def extract(raw):
    assert L["extract"](raw) == VOLS
    out = {}
    for vol in VOLS:
        key = str(vol["volume"])
        hits, lines, starts = [], raw[key], vol["lines"]
        for i, start in enumerate(starts):
            end = starts[i+1] if i < 59 else len(lines)-1
            for n in range(start, end+1):
                s = lines[n]
                if n == end and i < 59:
                    s = s[:L["HEAD"].search(s).start()]
                if n == start:
                    s = s[L["HEAD"].search(s).start():]
                for m in PATTERN.finditer(re.sub(r"[，。：、；《》\s「」]", "", s)):
                    hits.append(f"{i+1}:{n}:{m[1]}{m[2]}")
        out[key] = hits
    return out


def audit(hits):
    digest = sha256(json.dumps(hits, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    assert digest == "9e6ff0739800720cee4ebe26835b5270dcc35a823359714e1845cd4471ffcf1f"
    table = W["witnessed"]()
    records = L["compare"](VOLS)
    matches, anomalies, overlay, initial = {}, [], set(), set()
    for v in VOLS:
        volume = v["volume"]
        for code in hits[str(volume)]:
            num, n, xy = code.split(":")
            i = int(num)-1
            assert 0 <= i < 60 and v["lines"][i] <= int(n)
            assert int(n) <= (v["lines"][i+1] if i < 59 else v["length"]-1)
            x, y = xy
            day, j, u = L["Z"]["position"]((volume-733)*60+i)
            key, d = f"{day}{j}", (1-j) % 12
            assert (day, j) not in matches and records[day, j]["upper"] == u
            matches[day, j] = x
            expected = M["shift"](x, -d)
            table_value = table[day, d]["observed_trans"]
            if y != expected:
                overlay.add(key)
            if x != table_value[0]:
                initial.add(key)
            if key in overlay | initial:
                book, page, w = SCANS[key]
                anomalies.append(dict(day=day, ju=j, volume=volume, line=int(n), caption=xy,
                                      under_if_literal_x=expected, jingwei=table_value, upper=u,
                                      image=[book, page], witness=f"DLR-WIT-{w}"))
    assert len(matches) == 657 and len(overlay) == 12 and len(initial) == 8
    assert overlay & initial == {"甲戌3", "辛丑7"} and overlay | initial == SCANS.keys()
    assert len({tuple(x["image"]) for x in anomalies}) == 17
    assert [e["day"] for e in anomalies if e["caption"][1] == "日"] == ["癸酉"]
    assert len([e for e in anomalies if e["caption"][1] in M["B"]]) == 14
    assert [e["day"] for e in anomalies if e["caption"][1] in M["G"]
            and M["HOME"].get(e["caption"][1]) == e["under_if_literal_x"]] == ["丁卯", "甲戌"]
    missing = [f"{d}{j}" for d, j in records if (d, j) not in matches]
    assert Counter(j for d, j in records if (d, j) not in matches) == {1:54, 2:1, 6:1, 7:3, 8:1, 12:3}
    checks = json.loads((DATA.parent / "licheng-61-2777-r1.json").read_bytes())["rows"]
    shared = {(e["day"], e["ju"]): e["diagram"] for e in checks if (e["day"], e["ju"]) in matches}
    assert len(shared) == 54
    assert {k: v[0] for k, v in shared.items() if v[0] != matches[k]} == {
        ("丁卯", 3): "亥", ("己丑", 2): "?"}
    assert matches["丁卯", 3] == "丑"
    contrasts = []
    for day, j, other, expected in [
            ("甲戌", 3, "午", "后虎青蛇"), ("丁丑", 7, "亥", "阴勾贵朱"),
            ("己卯", 2, "丑", "朱空蛇虎"), ("辛丑", 7, "亥", "蛇虎青合"),
            ("己未", 8, "巳", "贵勾虎玄")]:
        x = matches[day, j]
        a, b = [M["generals"](day[0], (1-j) % 12, f) for f in (x, other)]
        assert a+b == expected
        contrasts.append([day, j, x, a, other, b])
    return dict(pattern="發用[支]加[一字]", locator_format="卷内序号:卷行:上下一对字",
                hits=hits, unmatched=missing, overlay=sorted(overlay), initial=sorted(initial),
                anomalies=anomalies, general_controls=contrasts,
                table_source="DLR-SRC-0016 六壬经纬卷二网络录表，经2779读取 observed_trans")


if __name__ == "__main__":
    data = json.loads(DATA.read_bytes())
    if len(sys.argv) == 2:
        assert extract(json.loads(Path(sys.argv[1]).read_bytes())) == data["hits"]
    assert audit(data["hits"]) == data
    print("PASS 720 / 657 exact phrases / 12 seat + 8 first with 2 shared / 18 locations on 17 scans")
