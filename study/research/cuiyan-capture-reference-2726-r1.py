"""Historical formal replay only; pinned old candidates, no real-world inference."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = "子丑寅卯辰巳午未申酉戌亥"
S = "甲乙丙丁戊己庚辛壬癸"
L = dict(zip(S, "寅辰巳未巳未申戌亥丑"))
V = dict(zip(S, "寅申巳亥巳寅申巳亥巳"))
P = dict(zip(B, "卯戌巳子辰申午丑寅酉未亥"))
E = {b:e for chars,e in [("寅卯","木"),("巳午","火"),("辰戌丑未","土"),("申酉","金"),("亥子","水")] for b in chars}
KE = {"木":"土","土":"水","水":"火","火":"金","金":"木"}
HE = {frozenset(x) for x in ("子丑","寅亥","卯戌","辰酉","巳申","午未")}
TR = [set(x) for x in ("申子辰","亥卯未","寅午戌","巳酉丑")]

def h(b,d): return B[(B.index(b)+d)%12]
def relation(a,b):
    if frozenset((a,b)) in HE: return "he"
    if a!=b and any({a,b}<=g for g in TR): return "pair"
    return "none"

def pinned(pin):
    raw=(ROOT/pin["path"]).read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==pin["sha"], pin["path"]
    return raw.decode("utf-8")

def main():
    d=json.loads((ROOT/"study/data/cuiyan-capture-reference-2726-r1.json").read_text(encoding="utf-8"))
    prev=json.loads(pinned(d["prior_table_pin"]))
    for pin in d["reference_pins"]: pinned(pin)
    table={}
    for pin in prev["tanyuan_pins"]:
        for line in pinned(pin).splitlines():
            m=re.fullmatch(r"([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)",line.strip())
            if not m: continue
            row=m[2].split()
            if len(row)!=12 or not all(re.fullmatch(r"[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}",x) for x in row): continue
            t=[x[1:] for x in row]
            assert m[1] not in table or table[m[1]]==t
            table[m[1]]=t
    assert set(table)=={S[i%10]+B[i%12] for i in range(60)}
    c,r,mat=Counter(),Counter(),Counter()
    for i in range(60):
        s,b=S[i%10],B[i%12]; v,p=V[s],P[b]
        k="punishment_over_virtue" if KE[E[p]]==E[v] else "virtue_over_punishment" if KE[E[v]]==E[p] else "neither"
        c[k]+=1;c["identity"]+=v==p
        tail=h(B[(i//10*10)%12],9)
        for u,t in enumerate(table[s+b]):
            shift=(u-B.index(L[s]))%12
            upper=h(b,shift)
            if t[0]==v:
                c["day_virtue_initial"]+=1
                a,z=relation(v,b),relation(v,upper)
                full=set(t) in TR
                c["he"]+=a=="he";c["trine_pair"]+=a=="pair"
                c["full_trine"]+=full;c["full_trine_not_pair"]+=full and a!="pair";c["full_in_pair"]+=full and a=="pair"
                mat[a,z]+=1
                r["on_branch"]+=upper==v
                r["on_branch_and_pair_or_he"]+=upper==v and a!="none"
                r["branch_base_he_or_pair"]+=a!="none"
                r["branch_upper_he_or_pair"]+=z!="none"
                r["both"]+=a!="none" and z!="none"
            if shift==9 and t[0]==tail:
                c["strict_tail_head"]+=1;c["strict_tail_head_day_jia"]+=s=="甲"
    assert dict(c)==d["counts"], c
    assert dict(r)==d["reference_counts"],r
    order=d["base_upper_matrix"]["rows"]
    assert [[mat[a,z] for z in order] for a in order]==d["base_upper_matrix"]["values"]
    sc=[]
    for shift in range(12):
        q=Counter()
        for x in B:
            y=h(x,shift)
            q["a" if KE[E[x]]==E[y] else "b" if KE[E[y]]==E[x] else "c"]+=1
            q["same"]+=E[x]==E[y]
        sc.append([q[k] for k in ("a","b","c","same")])
    assert sc==d["shift_counts"]
    f=Counter()
    for b in B[::2]:
        for shift in range(12):
            for n in "丑未":
                earth=h(n,-shift)
                direction=1 if earth in "亥子丑寅卯辰" else -1
                x=h(n,-3*direction)
                four=h(x,-3); normal=h(x,shift); tail=h(b,-3)
                f["domain"]+=1
                f["same_four_ordinary"]+=four==normal
                f["same_four_tail"]+=four==tail
                f["both"]+=four==normal==tail
    assert dict(f)==d["degree_four"]
    for day,shift,a,b,t in d["samples"]:
        assert h(L[day[0]],shift)==a and h(day[1],shift)==b
        assert table[day][B.index(a)]==t
    print("PASS: 60 days, 720 pinned candidate keys, 144 ordered hour-general pairs, 144 Jia profiles")

if __name__=="__main__": main()
