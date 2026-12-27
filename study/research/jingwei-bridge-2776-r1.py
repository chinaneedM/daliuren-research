"""Replay SESSION-2776 with the frozen research files. No network or chart engine."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/jingwei-bridge-2776-r1.json"
G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
DAY = f"[{G}][{B}]"
LODGES = dict(zip(G, "寅辰巳未巳未申戌亥丑", strict=True))
INDEX = "SESSION-2524-JINGWEI-720-DIFFERENCE-INDEX-R1.json"
TABLE = "https://wap.bjoshop.com/library/detail.asp?id=392364"


def note(n):
    path, = ROOT.glob(f"SESSION-{n}-*.md")
    return path.read_text(encoding="utf-8")


def old_index():
    tags = {}
    for day, group in re.findall(f"({DAY})" + r"(\d+[LTU]+(?:/\d+[LTU]+)*)", note(1287)):
        for pair in group.split("/"):
            column, flags = re.fullmatch(r"(\d+)([LTU]+)", pair).groups()
            key = day, (1 - int(column)) % 12
            assert 1 <= int(column) <= 12 and key not in tags
            tags[key] = flags
    assert Counter(tags.values()) == {"L": 22, "T": 8, "U": 5, "LT": 2, "LU": 2}
    return tags


def old_lessons():
    out = {}
    for n in range(1266, 1272):
        line, = (x for x in note(n).splitlines() if re.match(r"l\d+–", x))
        # A bare D inherits the day. 丁酉D9、D5 is one description of two cells.
        line = line.replace("丁酉D9、D5", "丁酉D9下4己/丁；丁酉D5")
        day = None
        for label, coords in re.findall(f"({DAY})?" + r"D(\d+[上下].*?)(?=[，；。（]|、D)", line):
            day = label or day
            key = day, int(re.match(r"\d+", coords)[0])
            assert day and key not in out
            out[key] = re.findall(r"[上下][1-4]./.", coords)
    assert len(out) == 26 and sum(map(len, out.values())) == 31
    return out


def old_trans():
    # Manual expansion of shared predicates in 1261 & 1264. A U has no old selection.
    out = {}
    for s in ("乙丑0辰丑辰辰丑戌 丁卯0卯子午卯子卯 己卯0卯子午卯子卯 辛卯0卯子午卯子卯 "
              "甲戌7子子寅子未寅 乙未9丑未未丑戌未 己亥1丑寅寅丑寅卯 "
              "甲午6申寅申寅申寅 乙酉7午丑申亥午丑 壬辰5酉寅未寅未子 "
              "丁卯1辰巳午 癸酉9午卯子 壬子8未卯亥 壬戌8未卯亥 "
              "戊辰6巳亥巳 戊戌6巳亥巳 乙卯7戌巳子").split():
        out[s[:2], int(s[2])] = (s[3:6], s[6:] or None)
    return out


def geometry(day, d):
    g, b = day
    a = LODGES[g]

    def h(x):
        return B[(B.index(x) + d) % 12]

    return h(h(b)) + h(b) + h(h(a)) + h(a), h(b) + b + h(a) + g


def replay():
    idx = json.loads((ROOT / INDEX).read_bytes())
    paths = [ROOT.parent / p for p in idx["batch_paths"]]
    pins = {p.name: sha256(p.read_bytes()).hexdigest() for p in
            [ROOT / INDEX, *paths, *(next(ROOT.glob(f"SESSION-{n}-*.md"))
                                    for n in [1261, 1262, 1263, 1264, *range(1266, 1272), 1287])]}
    old, letters, trans = old_index(), old_lessons(), old_trans()
    assert letters.keys() == {k for k, t in old.items() if "L" in t}
    assert trans.keys() == {k for k, t in old.items() if "U" in t or "T" in t}
    trans_index = {x["key"]: (group, x) for group in ("crosswalk", "residual") for x in idx[group]}
    lesson_index = {x["key"]: x for x in idx["lesson_anomalies"]}
    assert len(trans_index) == 33 and len(lesson_index) == 26
    lines, rows, totals, changes = [], [], [], Counter()
    for i, path in enumerate(paths):
        block = json.loads(path.read_bytes())
        assert block["source"]["url"] == TABLE and len(block["raw_day_blocks"]) == 10
        assert len(block["rows"]) == 120
        stats = [0, 0]
        for j, src in enumerate(block["raw_day_blocks"]):
            num = 10 * i + j
            day = G[j] + B[num % 12]
            assert src["day"] == day and src["line"] == 19 + 10 * num
            fields = ["".join(src[k].split()) for k in ("first", "middle", "last", "top", "bottom")]
            assert list(map(len, fields)) == [12, 12, 12, 48, 48]
            lines.extend(fields)
            for c in range(12):
                d = -c % 12
                key, name = (day, d), f"{day}/{d}"
                r = block["rows"][12*j+c]
                assert (r["day"], r["d"], r["column"]) == (day, d, c+1)
                assert r["source_lines"] == list(range(src["line"], src["line"]+5))
                seen = "".join(x[c] for x in fields[:3])
                top, bottom = (x[4*c:4*c+4] for x in fields[3:])
                assert (seen, top, bottom) == (r["observed_trans"], r["observed_top"], r["observed_bottom"])
                t, b = geometry(day, d)
                assert (t, b) == (r["expected_top"], r["expected_bottom"])
                diffs = ["上下"[pos//4] + str(1+pos%4) + x + "/" + y
                         for pos, (x, y) in enumerate(zip(top+bottom, t+b)) if x != y]
                assert letters.get(key, []) == diffs
                assert r["lesson_match"] == (not diffs) == (name not in lesson_index)
                if diffs:
                    hit = lesson_index[name]
                    assert (top, bottom, t, b) == tuple(hit[k] for k in
                        ("observed_top", "observed_bottom", "expected_top", "expected_bottom"))
                    stats[0] += 1
                    stats[1] += len(diffs)
                model = r["prior_model_trans"]
                assert r["trans_match"] == (seen == model) == (name not in trans_index)
                group = None
                if name in trans_index:
                    group, hit = trans_index[name]
                    assert (hit["observed"], hit["model"], hit["column"]) == (seen, model, c+1)
                before = old.get(key, "")
                after = ("L" if diffs else "") + ("T" if group else "")
                prior = None
                if key in trans:
                    reading, prior = trans[key]
                    assert reading == seen and ("U" in before) == (prior is None)
                    assert prior != reading
                changes[f"{before or '-'}>{after or '-'}"] += 1
                if before or after:
                    rows.append(dict(day=day, ju=c+1, d=d, first_line=src["line"],
                                     old=before, new=after, observed=seen, old_selected=prior,
                                     model_2524=model, group=group, lesson_diffs=diffs))
        totals.append(stats)
    assert len(rows) == 61 and len(lines) == 300 and len("".join(lines)) == 7920
    assert sum(bool(x["old"]) and bool(x["new"]) for x in rows) == 33
    assert sum(x["group"] == "crosswalk" for x in rows) == 24
    assert sum(x["group"] == "residual" for x in rows) == 9
    halves = {tuple(map(sum, zip(*batch))) for batch in combinations(totals, 3)}
    assert {n for m, n in halves if m == 13} == {13, 18}
    digest = sha256("".join(lines).encode("utf-8")).hexdigest()
    return dict(schema="DLR_JINGWEI_BRIDGE_2776_R1", table=TABLE, accessed="2026-12-27",
                normalized_300_lines_sha256=digest, pins=pins, lesson_counts_per_xun=totals,
                changes=dict(changes), rows=rows)


if __name__ == "__main__":
    result = replay()
    assert result == json.loads(FILE.read_bytes())
    print("PASS 720 keys, 7920 text positions, 31 lesson differences, 17 old transcriptions")
    print("39 + 55 - 33 = 61", result["changes"], result["lesson_counts_per_xun"])
