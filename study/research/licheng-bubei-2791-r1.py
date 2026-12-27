"""Join two transcriptions on sexagenary position and ordinal. Titles are observations."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/licheng-bubei-2791-r1.json"
Z = runpy.run_path(str(HERE / "zhizhi-bubei-2790-r1.py"))
HEAD = re.compile("〈(..)〉[「《]?(.{2})[《「，：」]{0,3}([一二三四五六七八九十]+)局")


def extract(volumes):
    out = []
    for v in range(733, 745):
        lines = volumes[str(v)]
        marked = [(n, m) for n, line in enumerate(lines) if n > 130 and (m := HEAD.search(line))]
        assert len(marked) == 60
        entry = dict(volume=v, length=len(lines),
                     body_digest=sha256("\n".join(lines[marked[0][0]:]).encode()).hexdigest(),
                     lines=[], variants={}, first=[], continued=[], body=[], specific=[])
        for p, (start, m) in enumerate(marked):
            day, ju, u = Z["position"]((v-733)*60+p)
            assert Z["NUM"][ju-1] == m[3]
            if m[1] != u[0] + day[0] or day != m[2]:
                entry["variants"][str(start)] = [m[1], m[2]]
            entry["lines"].append(start)
            end, next_header = marked[p+1] if p < 59 else (len(lines)-1, None)
            for n in range(start, end+1):
                fragment = lines[n]
                if n == end and next_header:
                    fragment = fragment[:next_header.start()]
                if n == start:
                    fragment = fragment[m.start():]
                # All eight +2 cases start a continuation, checked separately.
                for hit in re.finditer("不備", fragment):
                    if n == start:
                        entry["first"].append(start)
                    elif n == start+2 and hit.start() <= 3:
                        entry["continued"].append(start)
                    else:
                        entry["body"].append([start, n])
                    if hit.start() and fragment[hit.start()-1] in "陰陽隂":
                        entry["specific"].append([start, n, fragment[hit.start()-1]])
        out.append(entry)
    return out


def compare(volumes):
    obs = json.loads(Z["DATA"].read_bytes())["observation"]
    rows = Z["validate"](obs)
    assert [v["volume"] for v in volumes] == list(range(733, 745))
    for v in volumes:
        assert sorted(set(v["lines"])) == v["lines"] and len(v["lines"]) == 60
        assert v["lines"][-1] < v["length"]
        assert set(v["first"] + v["continued"]) <= set(v["lines"])
        assert set(v["first"]).isdisjoint(v["continued"])
        for p, line in enumerate(v["lines"]):
            day, ju, u = Z["position"]((v["volume"]-733)*60+p)
            r = rows[day, ju]
            assert r["upper"] == u
            r.update(volume=v["volume"], start=line, licheng=line in v["first"]+v["continued"])
    return rows


def check(vs):
    rows = compare(vs)
    assert [sum(len(v[k]) for v in vs) for k in ("variants", "first", "continued", "body")] == [11, 91, 8, 2]
    assert [(v["volume"], n, s) for v in vs for _, n, s in v["specific"]] == [
        (734, 914, "陽"), (740, 876, "陽"), (742, 170, "陽")]
    c = Counter((r["scope"], r["licheng"], r["title"]) for r in rows.values())
    assert c == {(1, 1, 1): 80, (1, 1, 0): 14, (1, 0, 1): 4, (1, 0, 0): 2,
                 (0, 1, 1): 1, (0, 1, 0): 4, (0, 0, 1): 1, (0, 0, 0): 614}
    assert {k for k, r in rows.items() if r["scope"] and not r["licheng"]} == {
        ("戊辰", 2), ("戊寅", 10), ("辛卯", 6), ("甲午", 9), ("癸卯", 11), ("甲辰", 11)}
    assert {k for k, r in rows.items() if not r["scope"] and r["licheng"]} == {
        ("丁丑", 7), ("甲辰", 9), ("癸丑", 4), ("癸丑", 11), ("甲寅", 9)}
    panels = json.loads((DATA.parent / "licheng-triads-2789-r1.json").read_bytes())["rows"]
    assert len(panels) == 22
    for p in panels:
        assert rows[p["day"], p["ju"]]["licheng"] == (p["heading"] != "未见不備")
    extra = json.loads(DATA.read_bytes())["scan_checks"]
    scans = {(x["day"], x["ju"]): x["title"] for x in extra}
    assert len(scans) == len(extra) == 12 and len({x["page"] for x in extra}) == 11
    assert scans.keys() == {k for k, r in rows.items() if r["scope"] != r["licheng"]} | {("己酉", 3)}
    assert all(rows[key]["licheng"] == observed for key, observed in scans.items())
    groups = Counter()
    for (day, ju), r in rows.items():
        u, l, _, _ = Z["M"]["analyze"](day, (1-ju) % 12)
        key = len(set(u)), len(set(zip(u, l, strict=True)))
        groups[key, "all"] += 1
        for field in ("licheng", "title"):
            groups[key, field] += int(r[field])
    assert {key: tuple(groups[key, f] for f in ("all", "licheng", "title"))
            for key, _ in groups} == {
        (1, 2): (5, 0, 0), (2, 3): (115, 4, 1), (3, 3): (50, 46, 42),
        (3, 4): (50, 48, 42), (4, 4): (500, 1, 1)}
    return c


if __name__ == "__main__":
    records = json.loads(DATA.read_bytes())["volumes"]
    if len(sys.argv) == 2:
        assert extract(json.loads(Path(sys.argv[1]).read_bytes())) == records
    check(records)
    print("PASS 12 x 60 / 91 opening + 8 continued / 2 body occurrences / 22 + 12 overlapping image comparisons")
