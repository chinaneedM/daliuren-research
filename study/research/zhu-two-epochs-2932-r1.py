"""Zhu's two stated forward epoch formulas: research comparison only."""
from fractions import Fraction as F
from pathlib import Path
import runpy
import json
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"data"
E=runpy.run_path(str(HERE/"zhu-epoch-appendix-2927-r1.py"))
G=E["G"]
def lv(y):
    n=y-1281
    assert n>=0
    return F("365.2425")*n-F(7*n*n,8*10**6)
def old_raw(y):
    n=4560+y-1554
    return F("365.25")*n-F(7*n*n,8*10**6)
def residue(x,c):
    return (x+c/2)%c-c/2
def row(y):
    a=E["accum"](y);b=lv(y)
    C=F("365.2575")
    old=(a-F("238.2239"))%C
    new=(b+F("78.8"))%C
    d=(a-F("55.6089"))%60
    e=(b+F("55.06"))%60
    delta=residue(new-old,C)
    assert residue(e-d,F(60))==delta
    raw=residue(b+F("78.8")-old_raw(y)+F("238.2239"),C)
    assert raw==F("-.000027125")+F(".00000225")*(y-1281)
    assert abs(delta-raw)<=F(".0000005")
    return [old,new,d,e,delta,E["accum"](y+1)-a,lv(y+1)-b]
def label(x):
    x=x%60
    return G[x//1],(100*(x%1))//1
def labels(y,i):
    a=E["accum"](y); b=lv(y)
    return (label(a-F("55.6089")+i*(E["accum"](y+1)-a)/4),
            label(b+F("55.06")+i*(lv(y+1)-b)/4))
def verify():
    d=json.loads((BASE/"zhu-two-epochs-2932-r1.json").read_text(encoding="utf-8"))
    for y,*v in d["rows"]:
        assert row(y)==list(map(F,v))
    lo,hi=d["expected"]["window"]
    count=day_diff=ke_diff=0
    for y in range(lo,hi+1):
        row(y)
        for i in range(4):
            a,b=labels(y,i)
            count+=1
            day_diff+=int(a[0]!=b[0])
            ke_diff+=int(a!=b)
    assert (count,day_diff,ke_diff)==(292,0,23)
    assert labels(1637,2)==(("丁卯",89),("丁卯",90))
    return dict(quarter_count=count,day_diff=day_diff,ke_diff=ke_diff)
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
