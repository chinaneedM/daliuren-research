"""Research replay on pinned historical transcriptions; not a transmission selector."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = "子丑寅卯辰巳午未申酉戌亥"
S = "甲乙丙丁戊己庚辛壬癸"
L = "寅辰巳未巳未申戌亥丑"
DN, NN = "丑子亥亥丑子丑午巳巳", "未申酉酉未申未寅卯卯"
F = {11,0,1,2,3,4}
def pinned(p):
    b = (ROOT / p["path"]).read_bytes()
    assert hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest() == p["sha"], p["path"]
    return b.decode("utf-8")

def main():
    data = json.loads((ROOT/"study/data/traveller-xuanwu-audience-2725-r1.json").read_text(encoding="utf-8"))
    table = {}
    rowre = re.compile(r"^([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)$")
    keyre = re.compile(r"^[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}$")
    for pin in data["tanyuan_pins"]:
        for line in pinned(pin).splitlines():
            m = rowre.fullmatch(line.strip())
            if not m: continue
            v = m[2].split()
            if len(v)!=12 or not all(keyre.fullmatch(x) for x in v): continue
            day, v = m[1], [x[1:] for x in v]
            assert day not in table or table[day]==v
            table[day] = v
    assert set(table)=={S[i%10]+B[i%12] for i in range(60)}
    def get(day,d):
        a=(B.index(L[S.index(day[0])])+d)%12
        return table[day][a]
    old=json.loads(pinned(data["old_candidate_pin"]))
    jing={}
    for pin in data["jingwei_pins"]:
        for row in json.loads(pinned(pin))["rows"]:
            k=(row["day"],row["d"]); assert k not in jing
            jing[k]=row["observed_trans"]
    for g in old["groups"]:
        day=g["day"]; hits=[]
        for d, t in enumerate(g["chains_D0_to_D11"]):
            assert t==get(day,d)==jing[day,d], (day,d)
            if t[-1]==B[(B.index(day[1])+d)%12]: hits.append(d)
        assert hits==data["three_way_counts"][day]
    geom, initial, final, alt, counts, months = (Counter() for _ in range(6))
    both=0
    for day, seq in table.items():
        st=S.index(day[0]); lodge=B.index(L[st]); branch=B.index(day[1]); n1=B.index(DN[st]); n2=B.index(NN[st])
        for d in range(12):
            a,c=(lodge+d)%12,(branch+d)%12
            t=tuple(B.index(x) for x in seq[a]); visible={a,(a+d)%12,c,(c+d)%12,*t}
            counts["cross_both_he"]+=((a+branch)%12==1 and (c+lodge)%12==1)
            counts["outer_he_inner_hai"]+=((a+c)%12==1 and (lodge+branch)%12==7)
            overlays={v for v,w in [(n1,n2),(n2,n1)] if (w+d)%12==v}
            if overlays:
                counts["noble_overlay_any"]+=1
                counts["noble_overlay_two_directions"]+=len(overlays)==2
                counts["noble_overlay_actual_upper_visible"]+=bool(overlays&visible)
                counts["noble_overlay_either_candidate_visible"]+=bool({n1,n2}&visible)
                counts["noble_overlay_both_candidates_visible"]+={n1,n2}<=visible
            for m,(cg,hg) in enumerate(zip(data["monthly"]["cheng"],data["monthly"]["hui"]),1):
                months[m]+={B.index(cg),B.index(hg)}<=visible
            for phase,n in enumerate((n1,n2)):
                e=(n-d)%12; s=1 if e in F else -1
                grid={(e+s*k)%12:k for k in range(12)}
                loc=next(i for i,v in grid.items() if v==9); x=(loc+d)%12
                counts["active_noble_earth_harm"]+=(n+e)%12==7
                if x in (4,10):
                    geom[day[0]]+=1
                    if t[0]==x: initial[day[0]]+=1
                    if t[-1]==x: final[day[0]]+=1
                    both+=t[0]==t[-1]==x
                na=(6 if phase==0 else 2) if day[0]=="庚" else n
                ea=(na-d)%12; sa=1 if ea in F else -1
                xa=(na-3*sa)%12
                if xa in (4,10):
                    alt["geometry"]+=1; alt["initial"]+=t[0]==xa; alt["final"]+=t[-1]==xa
    x=data["xuanwu"]
    assert dict(geom)==x["geometry_counts"] and dict(initial)==x["initial"] and dict(final)==x["final"] and both==x["both"]
    assert dict(alt)==x["alt_geng_excluded"]
    assert dict(counts)==data["audience_geometry"]
    assert [months[m] for m in range(1,13)]==data["monthly"]["presence_counts"]
    for day,d,a,c,t in data["examples"]:
        assert B[(B.index(L[S.index(day[0])])+d)%12]==a
        assert B[(B.index(day[1])+d)%12]==c
        assert get(day,d)==t
    print("PASS: pinned 720 candidates; 1440 general profiles; 3x60 equal, 24 coincidences; audience geometry and 15 examples")
if __name__=="__main__": main()
