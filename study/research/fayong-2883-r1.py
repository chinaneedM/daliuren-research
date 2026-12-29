"""Fayong and ruchuan. The optional line audit uses a supplied, numbered snapshot."""
from pathlib import Path
import re
import runpy
import sys

N = runpy.run_path(str(Path(__file__).with_name("no-ke-2880-r1.py")))
R, Q, B, need, form = [N[k] for k in ("R", "Q", "B", "need", "form")]


def data():
    return R["read"]("fayong-2883-r1.json")


def audit(rows):
    counts, adjacent, paired = [], [], []
    for i, line in enumerate(rows):
        hit = re.fullmatch(r"L(\d+): ?(.*)", line.rstrip("\r\n"))
        need(hit and int(hit[1]) == i, "line order")
        s = hit[2]
        n = s.count("發用")
        if n:
            counts.append([i, n])
        if re.search(r"[中末][傳𫝊].{0,5}發用|發用.{0,5}[中末][傳𫝊]", s):
            adjacent.append(i)
        if re.search(r"發用.{0,2}入[傳𫝊]", s):
            paired.append(i)
    need(len(rows) == 629, "snapshot coverage")
    return counts, adjacent, paired


def verify(d=None, rows=None):
    if d is None:
        d = data()
    counts = d["counts"]
    ids = [i for i, n in counts]
    need(ids == sorted(set(ids)) and len(ids) == 57 and
         sum(n for i, n in counts) == 70 and all(n > 0 for i, n in counts), "counts")
    need(d["adjacent"] == [173, 564] and d["paired"] == [512, 519, 541, 548, 572],
         "concordance")
    need([i for i, p, note in d["image_checks"]] == [254,321,519,523,567,572],
         "image anchors")
    for i, page, note in d["image_checks"]:
        need((i in ids) == (i != 567) and f"page={page}&" in d["links"][f"s{page}"],
             "image link")
    if rows is not None:
        need(audit(rows) == (counts, d["adjacent"], d["paired"]), "snapshot differs")
    c = d["control"]
    delta = (B.index(c["general"]) - B.index(c["hour"])) % 12
    key, u, layer, _ = form(c["day"], delta)
    need((c["day"], c["general"], c["hour"]) == ("戊寅","卯","戌"), "caption")
    need(key == "戊寅8" and u == c["upper"] == "戌卯未子" and layer == "贼", "form")
    z = Q["analyze"](key)
    need(z["positions"] == "34" and z["raw"] == "未子" and z["eligible"] == "子",
         "parity")
    start = z["eligible"]
    triple = "".join(R["move"](start, delta * j) for j in range(3))
    need(triple == c["triple"] and R["table"](key) == [triple]*4, "sequence")
    need(c["first"] == triple[0] == c["year_branch"] == "子" and
         c["end"] == triple[-1] == c["month_branch"] == "戌", "roles")
    return key, u, triple


if __name__ == "__main__":
    lines = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if len(sys.argv)>1 else None
    print(verify(rows=lines))
