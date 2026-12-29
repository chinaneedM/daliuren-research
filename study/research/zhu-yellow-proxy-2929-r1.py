"""Unfitted historical rate-table proxies, not Zhu's original rates or a production ephemeris."""
from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_right
import math, json, runpy
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"data"
E=runpy.run_path(str(HERE/"zhu-epoch-appendix-2927-r1.py"))
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def rnd(x,n):
    return int(x*n+F(1,2))
def sign(x):
    return (x>0)-(x<0)
class Proxy:
    def __init__(self):
        self.d=read("zhu-station-1594-2925-r1.json")
        self.e=read("equatorial-station-2923-r1.json")
        self.a=read("zhu-yellow-proxy-2929-r1.json")
        self.C=F(self.d["cycle"]); self.oldC=F(self.e["cycle"])
        self.R=list(map(F,self.e["R"])); self.r=list(map(F,self.e["rate"]))
        self.m=self.d["mansion_order"]
        self.width=list(map(lambda x:F(x,100),self.d["red_width_hundredths"]))
        self.s={}; x=F(0)
        for m,w in zip(self.m,self.width,strict=True):
            self.s[m]=x;x+=w
        assert x==self.C
    def convert(self,x,mode):
        if mode=="trig":
            C=float(self.C); eps=24*2*math.pi/C
            q=math.floor(float(x)/C)
            t=(float(x)-q*C)*2*math.pi/C
            p=math.atan2(math.cos(eps)*math.sin(t),math.cos(t))
            return q*C+(p%(2*math.pi))*C/(2*math.pi)
        scale=self.oldC/self.C if mode=="scaled" else F(1)
        y=x*scale; A=self.C*scale/4
        q=y//A; z=y-q*A
        if q%2==0:
            n=bisect_right(self.R,z)-1
            out=q*A+n+(z-self.R[n])/self.r[n]
        else:
            n=z//1
            out=q*A+self.R[n]+(z-n)*self.r[n]
        return out/scale
    def values(self,y,mode):
        winter=E["winter"](y,self.d)
        w=self.s[winter[6]]+winter[7]
        def arc(a,b):
            return self.convert(b-w,mode)-self.convert(a-w,mode)
        widths=[arc(self.s[m],self.s[m]+v) for m,v in zip(self.m,self.width,strict=True)]
        bounds=[arc(self.s[m],self.s[m]+F(r)) for p,m,r,z in self.d["bounds"]]
        return widths,bounds
    def counts(self,y,mode):
        a,b=self.values(y,mode)
        target=self.a["future_width_hundredths"]
        bound=self.a["second_bound_hundredths"]
        return [y,sum(rnd(x,100)==v for x,v in zip(a,target,strict=True)),sum(rnd(x,100)==v for x,v in zip(b,bound,strict=True))]
    def verify(self):
        a=self.a; d=self.d
        assert self.R[-1]+(self.C/4-91)*self.r[-1]==self.C/4==F("91.3125")
        assert sum(a["future_width_hundredths"])==36525
        f=a["future_width_hundredths"]; v=f[-6:]+f[:-6]
        # 角..箕, 斗..壁, 奎..参, 井..轸
        assert [sum(v[i:i+7]) for i in range(0,28,7)]==a["future_quarter_sums"]
        for mode in ("literal","scaled","trig"):
            w,b=self.values(1594,mode); u,c=self.values(1666,mode)
            ex=a["expected"][mode]
            bad="".join(m for m,x,y in zip(self.m,w,d["yellow_width_hundredths"],strict=True) if rnd(x,100)!=y)
            future_bad="".join(m for m,x,y in zip(self.m,u,f,strict=True) if rnd(x,100)!=y)
            assert 28-len(bad)==ex["now_width"] and 28-len(future_bad)==ex["future_width"]
            assert sum(sign(x-y)==sign(p-q) for x,y,p,q in zip(u,w,f,d["yellow_width_hundredths"],strict=True) if p!=q)==ex["sign_matches"]
            exact=list(map(lambda x:F(x[3]),d["bounds"]))
            err=max(abs(x-y) for x,y in zip(b,exact,strict=True))
            if mode=="trig":
                assert err>float(ex["now_max_bound_gt"])
                continue
            assert (bad,future_bad)==(ex["now_bad"],ex["future_bad"])
            assert err<F(ex["now_max_bound_lt"])
            assert sum(rnd(x,10000)==y*10000 for x,y in zip(b,exact,strict=True))==ex["now_round"]
            assert sum(x*10000//1==y*10000 for x,y in zip(b,exact,strict=True))==ex["now_trunc"]
            assert sum(rnd(x,100)==y for x,y in zip(c,a["second_bound_hundredths"],strict=True))==ex["future_bound"]
        scan=a["year_scan"]; rows=[self.counts(y,"literal") for y in range(scan["range"][0],scan["range"][1]+1)]
        mx=max(w+b for y,w,b in rows)
        assert mx==scan["max_total"]
        assert [y for y,w,b in rows if w+b==mx]==scan["best"]
        assert [y for y,w,b in rows if b==12]==scan["full_bound_matches"]
        assert [r for r in rows if 1664<=r[0]<=1668]==scan["neighbors"]
        return dict(max_total=mx,best=scan["best"],full_bound_matches=scan["full_bound_matches"])
def verify():
    return Proxy().verify()
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
