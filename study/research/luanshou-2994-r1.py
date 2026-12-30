"""Upper branch at stem and stem-home at branch are intersecting predicates."""
from pathlib import Path
import runpy

W = runpy.run_path(str(Path(__file__).with_name("wuyun-six-2991-r1.py")))
E = W["E"]
Q = E["Q"]
TABLES = E["tables"]()


def group(incoming):
    answer = {}
    for x in Q["all_choices"]():
        k = x["key"]
        g,b = k[:2]
        if not Q["over"](b,g):
            continue
        target = b if incoming else Q["HOMES"][g]
        p = 0 if incoming else 2
        if x["lessons"][p][0]!=target:
            continue
        answer[k] = (target,x["layer"],x["positions"],[t[k] for t in TABLES])
    return answer


def tally(rows,i):
    out = {"same":[], "other":[], "missing":[]}
    for k,(target,_,_,triples) in rows.items():
        start = triples[i][0]
        out["missing" if start=="□" else "same" if start==target else "other"].append(k)
    return out


def same_shape():
    # Keep the clause with an upper/lower conflict separate from selecting a first.
    result = []
    for x in Q["all_choices"]():
        down = "".join(str(i) for i,(a,b) in enumerate(x["lessons"],1) if Q["over"](a,b))
        up = "".join(str(i) for i,(a,b) in enumerate(x["lessons"],1) if Q["over"](b,a))
        if (down,up)==("1","4"):
            k = x["key"]
            result.append((k,x["lessons"][0][0],x["lessons"][3][0],[t[k][0] for t in TABLES]))
    return result


if __name__=="__main__":
    for side in [True,False]:
        rows = group(side)
        print("上门" if side else "自取",len(rows))
        for k,v in rows.items():
            print(k,*v)
        for i in range(3):
            print(i,tally(rows,i))
    print("both",sorted(group(True).keys() & group(False).keys()))
    for k,first,fourth,got in same_shape():
        print(k,first,fourth,"".join(got))
