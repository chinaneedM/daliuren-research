"""Research-only source constraint enumeration; no predictive or production rules."""
from pathlib import Path
from collections import Counter
import json
S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
G=("贵人","螣蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴","天后")
DATA=Path(__file__).resolve().parents[1]/"data"/"zhonghuang-noble-route-2913-r1.json"
def direction(e):
    return 1 if e%12 in (11,0,1,2,3,4) else -1
def candidates(row,pairs=None):
    o=(B.index(row["general"])-B.index(row["hour"]))%12
    obs=row["pairs"] if pairs is None else pairs
    return [(n,a,a==direction(n-o)) for n in range(12) for a in (1,-1)
            if all(G[((B.index(b)-n)*a)%12]==g for b,g in obs)]
def compatible(c,nobles,kind):
    return any(B[n] in nobles and {"std":std,"invert":not std,"forward":a==1,"reverse":a==-1}[kind] for n,a,std in c)
def census(rows,table,variant=None):
    counts=Counter(); totals=Counter()
    for row in rows:
        c=candidates(row,variant["pairs"] if variant and row["id"]==variant["id"] else None)
        d=S.index(row["day"][0]); t=B.index(row["hour"])
        hs=(2*(d%5)+t)%10
        order=table[d]
        day=3<=t<=8
        specs=[("day_set",order,"std"),("hour_set",table[hs],"std"),
               ("day_inverted_direction",order,"invert"),("day_all_forward",order,"forward"),
               ("day_all_reverse",order,"reverse"),("daytime_A",order[0 if day else 1],"std"),
               ("daytime_swapped",order[1 if day else 0],"std")]
        if row["birth"] is not None:
            specs.append(("birth_set",table[S.index(row["birth"][0])],"std"))
        for k,ns,mode in specs:
            totals[k]+=1
            counts[k]+=int(compatible(c,ns,mode))
    return {k:[counts[k],totals[k]] for k in totals}
def trine(a,b):
    return (B.index(a)-B.index(b))%12 in (4,8)
def opposition(a,b):
    return (B.index(a)-B.index(b))%12==6
def verify():
    d=json.loads(DATA.read_text(encoding="utf-8"))
    for r in d["rows"]:
        assert "".join(B[n] for n,a,std in candidates(r) if std)==r["nobles"]
    c=census(d["rows"],d["table_ordered"])
    assert c==d["expected"]
    v=d["variant"]
    row=next(r for r in d["rows"] if r["id"]==v["id"])
    assert "".join(B[n] for n,a,std in candidates(row,v["pairs"]) if std)==v["nobles"]
    alt=census(d["rows"],d["table_ordered"],v)
    assert alt["daytime_A"][0]==v["daytime_A_match_if_substituted"]
    assert alt["daytime_swapped"][0]==v["daytime_swapped_match_if_substituted"]
    for r in d["route_rows"]:
        assert trine(r["heaven"],r["earth"])==r["same_edge_trine"]
        assert trine(r["heaven"],r["day_branch"])==r["day_trine"]
        assert opposition(r["heaven"],r["day_branch"])==r["day_opposition"]
        base=next(x for x in d["rows"] if x["id"]==r["id"].split("-")[0])
        assert (B.index(r["earth"])+B.index(base["general"])-B.index(base["hour"]))%12==B.index(r["heaven"])
    edges=[sum(trine(B[(e+o)%12],B[e]) for e in range(12)) for o in range(12)]
    assert edges==d["expected_trine_edges_by_offset"]
    return c,alt,edges
if __name__=="__main__":
    print(verify())
