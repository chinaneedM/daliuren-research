"""Stage-by-stage comparison, conditional deletion only. Not a chart engine."""
from collections import Counter
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jiying-stages-2793-r1.json"
C = runpy.run_path(str(HERE / "cuiyan-roles-2792-r1.py"))
M = C["M"]
OLD = runpy.run_path(str(HERE / "seat-removal-2786-r1.py"))


def evaluate(day, u, l, t, a, drop=0):
    t, a = t.replace(str(drop), ""), a.replace(str(drop), "")
    p = t or a
    branches = set(u[int(i)-1] for i in p)
    ordered = "".join(x for x in M["B"] if x in branches)
    same = "".join(x for x in ordered if M["B"].index(x) % 2 == M["G"].index(day[0]) % 2)
    x, y, z = OLD["base"]["candidates"](u, l, drop-1)
    assert (x, y, set(z)) == (t, a, branches)
    return dict(drop=drop, direction="贼" if t else "克" if a else "无", positions=p,
                branches=ordered, same=same, filtered=same or ordered)


def replay():
    panels = [
        (5898, "壬辰", 8, "辰酉", "寅未子", "贼", 1, "日"),
        (5899, "癸巳", 5, "酉丑", "巳丑酉", "克", 1, "辰"),
        (5901, "癸巳", 9, "巳酉", "酉丑巳", "贼", 2, "日"),
        (5903, "辛巳", 6, "巳子", "未寅酉", "克", 3, "日")]
    samples = []
    for wit, day, j, anchors, trans, kind, count, word in panels:
        d = (1-j) % 12
        u, l, t, a = M["analyze"](day, d)
        assert u[::2] == anchors and M["chain"](trans[0], d) == trans
        stage = evaluate(day, u, l, t, a)
        assert (stage["direction"], len(stage["branches"])) == (kind, count)
        assert trans[0] in stage["filtered"]
        assert ("日" if C["pair"](u) == "23" else "辰") == word
        if day == "癸巳":
            assert "辰" not in u+l+trans
        if day == "辛巳":
            assert stage["positions"] == "1234" and stage["same"] == "巳未"
        samples.append(dict(witness=f"DLR-WIT-{wit}", day=day, ju=j, anchors=anchors,
                            diagram=trans, direction=kind, written_count=count, side=word,
                            upper=u, lower=l, computed=stage))
    diffs = {k: set() for k in "FSY"}
    positions, filtered = Counter(), Counter()
    changed, post, total, sizes = [], [], 0, Counter()
    for i in range(720):
        day, j, u = C["Z"]["position"](i)
        if len(set(u)) != 3:
            continue
        total += 1
        actual, l, t, a = M["analyze"](day, (1-j) % 12)
        assert actual == u
        if C["pair"](u) == "23":
            assert l[1] == l[2] and u[1] == u[2]
        f, s = C["predict"](day, u)
        y = C["lost"]("1324", u)
        assert y == (4 if u[0] == u[3] else 2)
        result = {k: evaluate(day, u, l, t, a, v) for k, v in zip("RFSY", [0, f, s, y], strict=True)}
        r = result["R"]
        sizes[len(r["filtered"])] += 1
        key = day, j
        for k in diffs:
            x = result[k]
            positions[k] += x["positions"] != r["positions"]
            if (x["direction"], x["branches"]) != (r["direction"], r["branches"]):
                diffs[k].add(key)
            filtered[k] += r["filtered"] != x["filtered"]
        for field in ("direction", "branches", "filtered"):
            assert result["F"][field] == result["Y"][field]
        if key in diffs["F"] | diffs["S"]:
            changed.append(dict(day=day, ju=j, upper=u, lower=l, results=result))
        values = [result[k]["filtered"] for k in "RFS"]
        if len(set(values)) > 1:
            post.append([day, (1-j) % 12, *[v or "无" for v in values]])
    assert total == 100 and sizes == {0: 18, 1: 66, 2: 16}
    assert positions == {"F": 34, "S": 32, "Y": 34}
    assert diffs["Y"] == diffs["F"] == {(x["day"], x["ju"]) for x in OLD["replay"]()["changed"]}
    assert len(diffs["S"]) == 6 and diffs["S"] & diffs["F"] == {("戊寅", 10)}
    assert filtered == {"F": 8, "S": 5, "Y": 8}
    assert len(changed) == 13 and len(post) == 12
    assert (diffs["F"] | diffs["S"]) - {(d, 1+(-delta) % 12) for d, delta, *_ in post} == {("辛巳", 8)}
    prior = next(HERE.parent.glob("SESSION-2120-*.md")).read_text(encoding="utf-8")
    for day, delta, *sets in post:
        assert f"|{day}D{delta}|" + "|".join(sets) + "|" in prior
    return dict(samples=samples, positions=positions, pre_filter={k: len(v) for k, v in diffs.items()},
                filtered=filtered, changed=changed, prior_2120=post)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 4 manuscript charts / 100 overlaps / 13 before vs 12 after parity / 12 old rows")
