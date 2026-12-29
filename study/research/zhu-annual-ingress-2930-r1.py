"""Conditional two-path annual solar reconstruction with explicit inherited rate proxy."""
from fractions import Fraction as F
from pathlib import Path
import json
import runpy

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"data"
M=runpy.run_path(str(HERE/"zhu-yellow-proxy-2929-r1.py"))
E=M["E"]
S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
ORDER="丑子亥戌酉申未午巳辰卯寅"

def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))

def P(n):
    return n+F(n,10**8)*(5133200-24600*n-31*n*n)

def Q(n):
    return n-F(n,10**8)*(4870600-22100*n-27*n*n)

def interpolate(fn,x):
    n=x//1
    return fn(n)+(x-n)*(fn(n+1)-fn(n))

def label(x):
    j=(x//1)%60
    return S[j%10]+B[j%12]+":"+str((100*(x%1))//1)

def direct_position(x,L):
    k=x//L
    u=x-k*L
    H=L/2
    if u<H:
        z=interpolate(P,u) if u<=F("88.91") else H-interpolate(Q,H-u)
    else:
        j=u-H
        z=H+interpolate(Q,j) if j<=F("93.71") else L-interpolate(P,L-u)
    return k*L+z

def crossing(rows,target):
    hits=[(j,lo,hi) for j,lo,hi in rows if lo<=target<hi]
    assert len(hits)==1
    j,lo,hi=hits[0]
    return j+(target-lo)/(hi-lo)

def annual(y):
    proxy=M["Proxy"]()
    L=E["accum"](y+1)-E["accum"](y)
    a=E["accum"](y)-F("55.6089")
    frac=a%1
    base=a//1
    H=L/2
    K=L/4
    D=L+F(".0075")-F(".0138")
    winter=E["winter"](y,proxy.d)
    w=proxy.s[winter[6]]+winter[7]
    fixed=interpolate(Q,K)
    t=[frac,frac+fixed,frac+H,frac+L-fixed,frac+L]
    N=[v//1-u//1 for u,v in zip(t,t[1:])]
    def raw(i,n):
        fn=(P,Q,Q,P)[i]
        return fn(N[i])-fn(N[i]-n) if i%2 else fn(n)
    start_rates=[raw(i,1) for i in range(4)]+[P(1)]
    night=[i*D/4-(v%1)*r for i,(v,r) in enumerate(zip(t,start_rates,strict=True))]
    A=[]
    corrections=[]
    for i,count in enumerate(N):
        diff=(night[i+1]-night[i]-raw(i,count))/count
        corrections.append(diff)
        for n in range(count):
            A.append((t[i]//1+n,night[i]+raw(i,n)+n*diff,
                      night[i]+raw(i,n+1)+(n+1)*diff))
        assert A[-1][2]==night[i+1]
    U=[(j,direct_position(j-frac,L),direct_position(j+1-frac,L)) for j,_,_ in A]
    for rows in (A,U):
        assert all(lo<hi for _,lo,hi in rows)
        assert all(x[0]+1==y[0] and x[2]==y[1] for x,y in zip(rows,rows[1:]))
        assert all(F(".94")<hi-lo<F("1.06") for _,lo,hi in rows)
    targets={b:proxy.convert(proxy.s[m]+F(red)-w,"literal")%proxy.C
             for b,m,red,_ in proxy.d["bounds"]}
    assert "".join(sorted(targets,key=targets.get))==ORDER
    rows=[]
    for b in ORDER:
        aa=crossing(A,targets[b]); bb=crossing(U,targets[b])
        rows.append(dict(p=b,anchor=aa-frac,direct=bb-frac,
                         anchor_label=label(base+aa),direct_label=label(base+bb),
                         lag=aa-frac-((1-B.index(b))%12)*L/12))
    return dict(season_elapsed=[v-frac for v in t],night_counts=N,
                daily_correction=corrections,rows=rows,
                max_midnight_difference=max(abs(x[1]-y[1]) for x,y in zip(A,U)))

def phase(t,days):
    ints=[(d-x,d+1-x) for x,d in zip(t,days,strict=True)]
    lo=max(a for a,b in ints); hi=min(b for a,b in ints)
    return lo,hi,max(sum(a<=v<b for a,b in ints) for v,_ in ints)

def lag_controls(rows):
    a=read("cross-art-solar-stations-2916-r1.json")
    l=read("song-leiji-2874-r1.json")["leiji"]
    t=[next(v["lag"] for v in rows if v["p"]==b) for b in a["order"]]
    W,M,C=(a[k] for k in ("wy_days","sanming_time_days","sanming_chen_days"))
    L=[F(r[2])+F(r[3],12) for r in l]
    phases=[phase(t,d) for d in (W,M,C)]
    assert all(lo>=hi for lo,hi,_ in phases)
    assert all(v>u for v,u in zip(t,L,strict=True))
    return dict(floor=[sum(x//1==d for x,d in zip(t,g,strict=True)) for g in (W,M)],
                phase_max=[n for _,_,n in phases],
                leiji_max_difference=max(abs(x-y) for x,y in zip(t,L,strict=True)))

def close(x,y,tol=F(".000002")):
    assert abs(x-F(str(y)))<tol,(x,y)

def verify():
    d=read("zhu-annual-ingress-2930-r1.json")
    assert d["order"]==ORDER
    same=0;diff=0;hours=F(0)
    for exp in d["years"]:
        out=annual(exp["year"])
        assert out["night_counts"]==exp["night_counts"]
        for key in ("season_elapsed","daily_correction"):
            for x,y in zip(out[key],exp[key],strict=True):
                close(x,y,F(".000000002") if key=="daily_correction" else F(".000002"))
        close(out["max_midnight_difference"],exp["max_midnight_difference"])
        for i,row in enumerate(out["rows"]):
            for k in ("anchor","direct"):
                close(row[k],exp[k+"_after"][i])
                assert row[k+"_label"]==exp[k+"_labels"][i],(exp["year"],row)
            same+=row["anchor_label"].split(":")[0]==row["direct_label"].split(":")[0]
            diff+=row["anchor_label"]!=row["direct_label"]
            hours=max(hours,24*abs(row["anchor"]-row["direct"]))
        ctrl=lag_controls(out["rows"])
        target=exp["lag_controls"]
        assert ctrl["floor"]==target["floor"] and ctrl["phase_max"]==target["phase_max"]
        close(ctrl["leiji_max_difference"],target["leiji_max_difference"])
    assert same==24 and diff==9 and hours<F(".125")
    return dict(ingresses=24,same_days=same,different_ke=diff,max_hours=float(hours))
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
