"""Exact 1594 table controls; no complete historical ephemeris is asserted."""
from fractions import Fraction as F
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]/"data"
def read(n):
    return json.loads((BASE/n).read_text(encoding="utf-8"))
def widths(d,k):
    return [(m,F(v,100)) for m,v in zip(d["mansion_order"],d[k+"_width_hundredths"],strict=True)]
def starts(rows):
    a=F(0); s={}
    for m,v in rows:
        s[m]=a
        a+=F(v)
    return s,a
def red_replay(d,origin="箕"):
    s,C=starts(widths(d,"red"))
    zero=s[origin] if origin!="虚六" else s["虚"]+6
    # Change coordinate origin together with every mansion and the palace anchor.
    first=(s["虚"]+F(d["center"])-C/24-zero)%C
    out=[]
    for i,(p,m,red,_) in enumerate(d["bounds"]):
        v=(first+i*C/12)%C
        local=(v-(s[m]-zero))%C
        assert 0<=local<dict(widths(d,"red"))[m]
        out.append(local)
    return out
def coords(rows,bounds):
    s,C=starts(rows)
    return [s[m]+F(v) for m,v in bounds],C
def residuals(rows,bounds):
    b,C=coords(rows,bounds)
    return [((b[i+6]-b[i])%C)-C/2 for i in range(6)]
def verify():
    d=read("zhu-station-1594-2925-r1.json")
    a=read("datong-annual-2866-r1.json")
    old=list((m,F(v)) for m,v in a["mansion_widths"])
    red,yel=widths(d,"red"),widths(d,"yellow")
    C=F(d["cycle"])
    assert starts(red)[1]==starts(yel)[1]==C
    assert F("365.2575")-C==F(".0075")
    for key,rows in (("red",red),("yellow",yel)):
        w=dict(rows)
        assert [sum(w[m] for m in group)*100 for group in ("斗牛女虚危室壁","奎娄胃昴毕觜参","井鬼柳星张翼轸","角亢氐房心尾箕")]==d[key+"_quarters"]
    for origin in ("箕","角","虚六"):
        assert red_replay(d,origin)==[F(r) for _,_,r,_ in d["bounds"]]
    y=[(m,F(v)) for _,m,_,v in d["bounds"]]
    oldb={p:(m,F(v)) for p,m,v in a["mansion_bounds"]}
    ob=[oldb[p] for p in d["order"]]
    b,c=coords(yel,y)
    assert [(b[(i+1)%12]-v)%c for i,v in enumerate(b)]==list(map(F,d["expected_yellow_widths"]))
    for name,rows,bb in (("correct",yel,y),("old_width_new_bounds",old,y),("new_width_old_bounds",yel,ob)):
        assert residuals(rows,bb)==list(map(F,d["opposite_residuals"][name]))
    def rounded(x):
        return F((100*x+F(1,2))//1,100)
    assert [rounded(v) for m,v in y]==list(map(F,d["jc_current_rounded"]))
    alts=d["pdf_extraction_alternatives"]
    assert F(alts["毕"])>dict(yel)["毕"]
    for m,idx,delta in (("尾",10,F(-1)),("胃",3,F("-.08"))):
        alt=[(q,F(alts[m]) if q==m else v) for q,v in y]
        orig=residuals(yel,y)
        changed=residuals(yel,alt)
        assert changed[idx%6]-orig[idx%6]==delta
        assert all(x==z for i,(x,z) in enumerate(zip(orig,changed)) if i!=idx%6)
    return {"red_exact":len(d["bounds"]),"opposite_max":str(max(map(abs,residuals(yel,y))))}
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
