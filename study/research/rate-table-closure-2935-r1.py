"""Exact audit of a historical-rate transcription branch; never mutates the prior files."""
from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_right
import json
import runpy
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"data"
M=runpy.run_path(str(HERE/"zhu-yellow-proxy-2929-r1.py"))
H=runpy.run_path(str(HERE/"equatorial-station-2923-r1.py"))
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def discrepancies(R,r):
    return [[i,str(R[i+1]-R[i]-r[i])] for i in range(len(R)-1) if R[i+1]-R[i]!=r[i]]
def endpoint(R,r,C):
    A=C/4
    # Gap at the positive odd-quadrant end, and excess at the even-quadrant end.
    return A-(R[-1]+(A-91)*r[-1]), 91+(A-R[-1])/r[-1]-A
def older_values(d,a,w,rates):
    C=F(d["cycle"])
    s,total=H["starts"](d["red_mansion_widths"])
    assert total==C
    R=list(map(F,d["R"]))
    def project(x):
        return H["convert"](x-w,C,R,rates)
    widths=[project(s[m]+F(v))-project(s[m]) for m,v in d["red_mansion_widths"]]
    first=s["虚"]+F(d["center"])-C/24
    lookup={p:m for p,m,_ in a["mansion_bounds"]}
    bounds=[project((first+i*C/12)%C)-project(s[lookup[b]]) for i,b in enumerate(d["order"])]
    return widths,bounds
def verify():
    d=read("rate-table-closure-2935-r1.json")
    e=read("equatorial-station-2923-r1.json")
    R=list(map(F,e["R"]))
    old=list(map(F,e["rate"]))
    new=old.copy()
    k=d["observed_current_point"]
    i=k["i"]
    assert (i,R[i],R[i+1],old[i])==(84,F(k["R"]),F(k["next"]),F(d["legacy84"]))
    new[i]=F(k["r"])
    assert new[i]==R[i+1]-R[i]
    c=d["closure"]
    assert discrepancies(R,old)==c["old_nonclosing"]
    assert discrepancies(R,new)==c["new_nonclosing"]
    assert old[i]-new[i]==F(c["old_odd_left_excess"])
    assert 1-new[i]/old[i]==F(c["old_even_jump"])
    assert (R[-1],old[-1])==(F(c["final_R"]),F(c["final_rate"]))
    assert endpoint(R,old,F(c["literal_cycle"]))==(F(c["literal_odd_gap"]),F(c["literal_even_excess"]))
    assert endpoint(R,new,F(c["old_cycle"]))==(F(c["old_odd_gap"]),F(c["old_even_excess"]))
    p=M["Proxy"]()
    q=M["Proxy"]()
    q.r=new.copy()
    assert p.r==old
    lo,hi=d["scan"]["years"]
    scores=[]
    affected=0
    for y in range(lo,hi+1):
        a,b=p.values(y,"literal"),q.values(y,"literal")
        affected+=int(a!=b)
        widths,bounds=b
        score=sum(M["rnd"](x,100)==v for x,v in zip(widths,q.a["future_width_hundredths"],strict=True))
        score+=sum(M["rnd"](x,100)==v for x,v in zip(bounds,q.a["second_bound_hundredths"],strict=True))
        scores.append((y,score))
    mx=max(score for _,score in scores)
    assert len(scores)==d["scan"]["year_count"]
    assert affected==d["scan"]["affected"]==0
    assert mx==d["scan"]["max_total"]
    assert [y for y,score in scores if score==mx]==d["scan"]["best"]
    a=read("datong-annual-2866-r1.json")
    num=0
    for w in map(F,d["older"]["w"]):
        num+=int(older_values(e,a,w,old)!=older_values(e,a,w,new))
    assert num==d["older"]["affected"]==0
    return dict(whole_segments=len(R)-1,old_nonclosing=1,new_nonclosing=0,years=len(scores),affected=affected,older_cases=len(d["older"]["w"]),best=d["scan"]["best"],max_total=mx)
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
