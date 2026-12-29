"""Route comparisons on recorded initial/middle pairs, not a charting rule."""
from collections import Counter
from pathlib import Path
import runpy

W = runpy.run_path(str(Path(__file__).with_name("wheel-relation-2876-r1.py")))
R, Q, B, need = [W[k] for k in ("R","Q","B","need")]


def data():
    return R["read"]("fanyin-po-2879-r1.json")


def route(a):
    if not a["raw"]:
        return "无"
    if len(set(a["raw"])) == 1:
        return "单" if len(a["raw"]) == 1 else "重"
    return "比" if len(a["eligible"]) == 1 else "涉"


def walk(d):
    base = W["data"]()
    xing = W["permutation"](base["xing"])
    po = W["permutation"](base["po"])
    z = d["zongjing"]
    need(len(z["main"]) == 6 and set("".join(z["main"])) == set(B), "six pairs")
    for (a,b), c in zip(z["main"],z["small"], strict=True):
        need(po[a] == b and R["move"](b,6) == c and b!=c, "small print")
    need(d["bingheng"]["pair"] == "酉子" and d["bingheng"]["example"] == "巳亥巳",
         "different examples")
    for day in Q["CYCLE"]:
        key = day+"7"
        a = Q["analyze"](key)
        need(a["delta"] == 6, "opposition")
        mode = route(a)
        if mode == "无":
            continue
        observed = [v[key] for v in R["TABLES"].values()]
        # Hold out the final branch. Do not infer a route from the majority of endings.
        first, mid = observed[3][:2]
        need(first in a["eligible"] and mid == R["move"](first,6), "F pair")
        special = xing[mid] == mid
        ambiguous = mode in ("比","涉")
        by_xing = po[mid] if special else xing[mid]
        finals = [first,by_xing,first if ambiguous else by_xing,
                  po[mid] if special else first if ambiguous else xing[mid],
                  first if special else xing[mid]]
        yield day, dict(first=first, middle=mid, mode=mode, self=special,
                        paths=[first+mid+u for u in finals], observed=observed)


def verify(d=None):
    if d is None:
        d = data()
    rows = dict(walk(d))
    counts = Counter(r["mode"] for r in rows.values())
    need(counts == {"重":4,"单":28,"比":16,"涉":6}, "route counts")
    overlaps = {k for k,r in rows.items() if r["paths"][2]!=r["paths"][3]}
    need(overlaps == {"乙亥","乙巳","戊辰","戊戌","乙卯","乙酉"}, "priority cases")
    need(sum(r["self"] for r in rows.values())==28, "middle self")
    need({a for a in overlaps if a in W["data"]()["two"]} == {"乙卯","乙酉"}, "nine")
    need(all(rows[k]["paths"][1] == "卯酉子" for k in W["data"]()["two"]), "wheel")
    need(all(k in rows for k in d["diagnostic"]), "diagnostic days")
    counts = [sum(r["observed"][3]==r["paths"][i] for r in rows.values())
              for i in range(5)]
    need(counts == [54,18,30,24,46], "agreement with F")
    complete = {b:0 for b in R["TABLES"]}
    exceptions = {}
    for k,r in rows.items():
        for b,v in zip(complete,r["observed"],strict=True):
            if v == "□□□":
                exceptions[k,b] = v
                continue
            complete[b] += 1
            need(v[0]==v[2] and R["move"](v[0],6)==v[1], "observed pattern")
            if v != r["observed"][3]:
                exceptions[k,b] = v
    need(exceptions == {("乙巳","K"):"卯酉卯",("乙巳","D"):"□□□",("乙丑","D"):"□□□"},
         "do not fix editions")
    # Count common readings separately from the number of complete columns.
    need(sum(len(set(r["observed"]))==1 for r in rows.values())==52, "unanimous")
    return dict(counts=counts, overlaps=sorted(overlaps), complete=complete,
                subset=[(k,rows[k]["mode"],rows[k]["paths"]) for k in d["diagnostic"]])


if __name__ == "__main__":
    print(verify())
