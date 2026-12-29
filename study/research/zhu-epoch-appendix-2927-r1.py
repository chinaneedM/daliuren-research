"""Exact arithmetic replay of Zhu's stated calendar, not a production ephemeris."""
from fractions import Fraction as F
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]/"data"
S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
G=[S[i%10]+B[i%12] for i in range(60)]
TERMS=("冬至","春分","夏至","秋分")
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def correction(y):
    n=4560+y-1554
    return F((F(7*n*n,8)+F(1,2))//1,10**6)
def accum(y):
    return (4560+y-1554)*F("365.25")-correction(y)
def winter(y,red):
    a=accum(y)
    z=(a-F("55.6089"))%60
    ra=(a-F("238.2239"))%F("365.2575")
    m=red["mansion_order"]
    widths=list(map(lambda x:F(x,100),red["red_width_hundredths"]))
    pos=(sum(widths[:m.index("角")])+ra)%F("365.25")
    for name,width in zip(m,widths):
        if pos<width:
            return [correction(y),a,accum(y+1)-a,G[z//1],z%1,ra,name,pos]
        pos-=width
    raise ValueError("coordinate")
def pair(civil_year,i,corrected=False):
    # Civil-year winter belongs to the next winter year.
    y=civil_year+(i==0)
    L=accum(y+1)-accum(y)
    z=accum(y)-F("55.6089")+L*i/4
    d=F("55.06")+(y-1281)*F("365.2425")+F("365.2425")*i/4
    if corrected and i%2:
        def Q(n):
            return F(n,10**8)*(4870600-22100*n-27*n*n)
        u=L/4
        n=u//1
        v=Q(n)+(u-n)*(Q(n+1)-Q(n))
        sign=-1 if i==1 else 1
        z+=sign*v
        d+=sign*F("2.4014")
    return z%60,d%60
def day(x):
    return G[x//1]
def label(x):
    return (day(x),int((x%1)*100))
def yearname(y):
    return G[(y-4)%60]
def diffset(corrected=False):
    out={}
    for y in range(1594,1654):
        for i,t in enumerate(TERMS):
            z,d=pair(y,i,corrected)
            if day(z)!=day(d):
                out[y,t]=(yearname(y),day(z),day(d))
    return out
def verify():
    a=read("zhu-epoch-appendix-2927-r1.json")
    red=read("zhu-station-1594-2925-r1.json")
    for row in a["winter_inputs"]:
        y,*v=row
        expected=[F(v[0]),F(v[1]),F(v[2]),v[3],F(v[4]),F(v[5]),v[6],F(v[7])]
        assert winter(y,red)==expected
    assert winter(1594,red)[3]=="己卯"
    actual=diffset()
    source={}
    for t,rows in a["appendix24"].items():
        for name,z,d in rows:
            y=next(y for y in range(1594,1654) if yearname(y)==name)
            source[y,t]=(name,z,d)
    assert all(actual[k]==v for k,v in source.items())
    assert len(source)==24
    assert [sum(t==u for y,t in actual) for u in TERMS]==[6,6,7,6]
    extra=set(actual)-set(source)
    assert extra=={(1637,"夏至")}
    assert all((G.index(v[2])-G.index(v[1]))%60==1 for v in actual.values())
    for y,i,z,kz,d,kd in a["appendix20"]:
        u,v=pair(y,i)
        assert label(u)==(z,kz) and label(v)==(d,kd),(y,i,label(u),label(v))
    assert len(a["appendix20"])==20
    corrected=diffset(True)
    assert [sum(t==u for y,t in corrected) for u in TERMS]==[6,6,7,5]
    assert len(set(corrected)&set(source))==12
    return dict(summary_match=len(source),actual_discrepancies=len(actual),detail_match=20,extra="1637 夏至")
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
