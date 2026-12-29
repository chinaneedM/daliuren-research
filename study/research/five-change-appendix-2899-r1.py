"""Research-only comparison of appendix coordinates and one stateful candidate."""
from pathlib import Path
import json

S = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
BASE = Path(__file__).resolve().parents[1] / "data"

def read(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))

def origin(a):
    return 2*(a%5)

def shift(seq, n):
    return "".join(B[(B.index(b)+n)%12] for b in seq)

def targets(d, o):
    return "".join(b for i,b in enumerate(B) if (o+i)%10 == d)

def sequence(d, t):
    used = [origin(d)]
    trace = []
    while len(used)<5:
        a=(used[-1]+t)%10
        rejected=[]
        for _ in range(5):
            q=origin(a)
            if q not in used:
                used.append(q)
                trace.append((S[a],"".join(rejected)))
                break
            rejected.append(S[a])
            a=(a+2)%10
        else:
            raise AssertionError("unvisited origin not found")
    return "".join(S[o] for o in used), trace, [targets(d,o) for o in used]

def verify():
    a=read("five-change-appendix-2899-r1.json")
    old=read("seven-body-2897-r1.json")
    assert [r["hour"] for r in a["rows"]]==[r["hour"] for r in old["rows"]]
    counts=dict(appendix_prose_rows=0,appendix_figure_rows=0,
                appendix_prose_positions=0,appendix_figure_positions=0,
                skip_origin_rows=0,skip_origin_positions=0,
                full_seed_count=0,valid_initial_day_in_first_fixed_table=0)
    for r,o in zip(a["rows"],old["rows"]):
        t=B.index(r["hour"])
        app=r["appendix_heaven"]
        ori=r["origin_inferred"]
        assert len(app)==len(ori)==5
        # Only compare derived branches, never normalize printed stem variants.
        assert all(b in targets(0,S.index(s)) for b,s in zip(app,ori))
        for s,k in zip(ori,r["anchors"]):
            if k is not None:
                assert origin(S.index(k))==S.index(s)
        out=shift(app,t)
        for layer,key in (("prose","prose"),("diagram","figure")):
            counts["appendix_"+key+"_rows"]+=int(out==o[layer])
            counts["appendix_"+key+"_positions"]+=sum(x==y for x,y in zip(out,o[layer]))
        predicted=sequence(0,t)[0]
        counts["skip_origin_rows"]+=int(predicted==ori)
        counts["skip_origin_positions"]+=sum(x==y for x,y in zip(predicted,ori))
    for i in range(60):
        d,b=i%10,B[i%12]
        counts["valid_initial_day_in_first_fixed_table"]+=int(b in targets(d,origin(d)))
        for t in range(12):
            out,trace,_=sequence(d,t)
            assert set(out)==set("甲丙戊庚壬") and len(trace)==4
            counts["full_seed_count"]+=1
    assert counts==a["expected"]
    g=a["gui"]
    out,tr,candidates=sequence(9,4)
    assert out==g["origins"] and "".join(x[0] for x in tr)==g["skip_anchors"]
    assert tr[-1][1]==g["final_skipped"]
    assert all(b in opts for b,opts in zip(g["source_targets"],candidates))
    return counts
if __name__=="__main__":
    print(verify())
