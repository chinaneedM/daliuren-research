"""Counterfactual Xin lodging audit, restricted to deterministic direct-ke candidates."""
from pathlib import Path
from collections import Counter
import runpy

L = runpy.run_path(str(Path(__file__).with_name("lianru-nine-2881-r1.py")))
R, B, options, move = (L[k] for k in ("R", "B", "options", "move"))

def triple(branch, seat, delta):
    upper, pool = options("辛", branch, seat, delta)
    return (upper, pool,
            "".join(move(pool,i*delta) for i in range(3)) if len(pool)==1 else None)

def audit():
    counts = Counter()
    rows = {}
    for branch in "丑卯巳未酉亥":
        for j in range(2,13):
            if j == 7:
                continue
            d = (13-j)%12
            a = triple(branch,"戌",d)[2]
            c = triple(branch,"丑",d)[2]
            if a and c:
                if a == c:
                    counts["same"] += 1
                else:
                    counts["different"] += 1
                    key = "辛"+branch+str(j)
                    rows[key] = (a,c,R["table"](key))
            elif a:
                counts["only_xu"] += 1
            elif c:
                counts["only_chou"] += 1
            else:
                counts["neither"] += 1
    compare = {}
    for index, book in enumerate("KTDF"):
        valid = [(a,c,read[index]) for a,c,read in rows.values()
                 if len(read[index])==3 and set(read[index]) <= set(B)]
        compare[book] = (len(valid),sum(a==v for a,c,v in valid),
                         sum(c==v for a,c,v in valid),
                         sum(a!=v and c!=v for a,c,v in valid))
    return dict(counts),rows,compare

if __name__ == "__main__":
    print(audit())
