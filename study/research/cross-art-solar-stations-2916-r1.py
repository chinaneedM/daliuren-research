"""Research-only comparison of historical solar-station tables."""
from pathlib import Path
from fractions import Fraction as F
import json
BASE=Path(__file__).resolve().parents[1]/"data"

def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))

def count_eq(a,b):
    return sum(x==y for x,y in zip(a,b,strict=True))

def phase_bounds(t,days):
    ints=[(12*d-x,12*(d+1)-x) for x,d in zip(t,days,strict=True)]
    lo=max(a for a,b in ints)
    hi=min(b for a,b in ints)
    n=max(sum(a<=v<b for a,b in ints) for v,_ in ints)
    return {"intersection":[lo,hi],"max_overlap":n}

def distance(start,end,order,counts,extra):
    i,j=order.index(start[0]),order.index(end[0])
    if not (0<=start[1]<=counts[i] and 0<=end[1]<=counts[j]):
        return None
    result=end[1]-start[1]
    while i!=j:
        result+=counts[i]+extra
        i=(i+1)%len(order)
    return result

def rate_bounds(t,dist):
    ints=[(F(12*(y-1),x),F(12*(y+1),x)) for x,y in zip(t,dist,strict=True) if y is not None]
    lo=max(a for a,b in ints)
    hi=min(b for a,b in ints)
    n=max(sum(a<=v<=b for a,b in ints) for v,_ in ints)
    return {"lower":str(lo),"upper":str(hi),"max_overlap":n}

def verify():
    d=read("cross-art-solar-stations-2916-r1.json")
    L=read("song-leiji-2874-r1.json")["leiji"]
    s=read("daquan-stations-2870-r1.json")
    order=s["mansion_order"]; counts=s["numbered_degrees"]
    assert "".join(r[0] for r in L)==d["order"]
    t=[12*r[2]+r[3] for r in L]; ends=[[r[4],r[5]] for r in L]
    W,M,C=d["wy_days"],d["sanming_time_days"],d["sanming_chen_days"]
    e=d["expected"]
    result=dict(wy_sm_day_equal=count_eq(W,M),
        wy_sm_day_diff="".join(b for b,w,m in zip(d["order"],W,M,strict=True) if w!=m),
        floor_wy_equal=count_eq([x//12 for x in t],W),
        floor_sm_equal=count_eq([x//12 for x in t],M),
        sm_chen_equal=count_eq(M,C),elapsed_shichen=t)
    for label in ("sk","ngj"):
        pairs=[(a,b) for a,b in zip(ends,d["sanming_"+label+"_entry"],strict=True) if b is not None]
        assert all(a[0]==b[0] for a,b in pairs)
        result[label+"_entry_match"]=[sum(a==b for a,b in pairs),len(pairs)]
    result["phase"]={k:phase_bounds(t,v) for k,v in (("wy",W),("sm",M),("chen",C))}
    ds={k:[distance(a,b,order,counts,n) for a,b in zip(d["leiji_middle_qi_position"],ends,strict=True)] for k,n in (("N",0),("N_plus_1",1))}
    for k,v in ds.items():
        result["distance_"+k]=v
    result["within_one_degree"]={k:sum(y is not None and abs(12*y-x)<=12 for x,y in zip(t,v,strict=True)) for k,v in ds.items()}
    result["exact_one_degree_per_day"]={k:sum(y is not None and 12*y==x for x,y in zip(t,v,strict=True)) for k,v in ds.items()}
    result["constant_rate"]={k:rate_bounds(t,v) for k,v in ds.items()}
    assert result==e,(result,e)
    return result

if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
