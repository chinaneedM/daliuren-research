"""Classify Jingwei initials under an explicit crosswalk. Never impute a Cuiyan plate."""
from collections import Counter
from pathlib import Path
import runpy
import json

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/cuiyan-counts-2814-r1.json"
A = runpy.run_path(str(HERE / "jingwei-eighty-two-2810-r1.py"))
M, F = A["M"], A["F"]
WIT = {"C27":6185,"C28":6186,"C29":6187,"C40":6188,"C41":6189,"F114":6190,"F115":6191,"F121":6192}
OBS = [
    ("癸未9", "见机", "酉丑巳", ["C27", "F114"]),
    ("庚辰11", "察微", "申戌子", ["C28", "F114"]),
    ("戊辰6", "复等", "子未寅", ["C28", "F115"]),
    ("戊戌7", "返吟段", "巳亥巳", ["C40", "F121"]),
]


def label(r, x):
    if x not in r["retained"]:
        return "候选外"
    if x in r["rank"] and len(r["rank"]) > 1:
        return "复等"
    return {"孟": "见机", "仲": "察微", "季": "季"}[r["retained"][x]["rank"]]


def replay():
    m = A["replay"]()
    assert m == json.loads(A["DATA"].read_bytes())
    plate = {r["key"]: r for r in m["rows"]}
    old = json.loads((HERE.parent / "SESSION-2524-CUIYAN-COUNT-SCOPE-AND-WITNESS-AUDIT-R1.json").read_bytes())
    prev = {r["key"][:2]+str(1+(-int(r["key"][3:])) % 12): r for r in old["rows"]}
    assert len(prev) == len(plate) == 82 and prev.keys() == plate.keys()
    changes, rows, alternative = [], [], []
    for k, item in plate.items():
        before = prev[k]
        initial = item["G"][0]
        base = label(item, item["rank"][0])
        observed = label(item, initial)
        assert base == before["baseline_class"] and label(item, before["observed_initial"]) == before["observed_class"]
        if item["G"] != before["observed_trans"]:
            changes.append(k)
        for branch in item["retained"]:
            if base == "见机" and label(item, branch) == "察微":
                alternative.append(dict(key=k, instead_of=item["rank"], candidate=branch))
        rows.append(dict(key=k, page_JG=item["plate_JG"], default=base, prior=before["observed_class"],
                         scan=observed, G=item["G"], prior_text=before["observed_trans"]))
    assert changes == ["甲午7"]
    assert [r["key"] for r in rows if r["default"] != r["scan"]] == ["乙卯6"]
    assert len(alternative) == len({v["key"] for v in alternative}) == 24
    hist = {t: dict(Counter(r[t] for r in rows)) for t in ["default", "prior", "scan"]}
    assert hist["default"] == {"见机": 54, "察微": 25, "复等": 3}
    assert hist["prior"] == {"见机": 52, "察微": 26, "复等": 3, "候选外": 1}
    assert hist["scan"] == {"见机": 53, "察微": 26, "复等": 3}
    for flip in alternative:
        assert Counter("察微" if r["key"] == flip["key"] else r["default"] for r in rows) == hist["scan"]
    assert [r["key"] for r in rows if r["scan"] == "复等"] == ["戊辰6", "戊辰7", "戊戌7"]
    examples = []
    for k, heading, sequence, pages in OBS:
        r = plate[k]
        shift = (1-int(k[2:])) % 12
        q = F["choose"](k[:2], shift)
        assert r["G"] == sequence == M["chain"](sequence[0], shift)
        assert heading == "返吟段" or heading == label(r, sequence[0])
        examples.append(dict(key=k, heading=heading, seq=sequence, witnesses=[WIT[p] for p in pages],
                             upper=q["upper"], lower=q["lower"], thief=q["thief"],
                             eligible=q["eligible"], Jingwei=r["plate_JG"]))
    gloss = plate["丁卯3"]
    assert gloss["rank"] == "丑" and gloss["depth"] == "亥"
    counts = {b: [F["harm"](b, 10, True, skip)[1] for skip in (False, True)] for b in "丑亥"}
    assert counts == {"丑": [2, 1], "亥": [6, 5]}
    return dict(witnesses=WIT, count_readings={"C28": "□三", "transcript": "十三", "F115": "三"},
                examples=examples, gloss_only=dict(key="丁卯3", counts_with_without_start=counts,
                                                   explicit_initial="亥", Jingwei=gloss["G"]),
                projected_counts=hist, hypothetical_single_changes=alternative, rows=rows)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS two image sequences / 4 explicit examples + 1 gloss / 82 keys / 24 possible single changes")
