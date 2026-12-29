"""Source-identity and civil-year boundary controls; no automatic historical calendar selection."""
from datetime import date,timedelta
from pathlib import Path
import json
import runpy
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"data"
M=runpy.run_path(str(HERE/"datong-pingqi-2864-r1.py"))
S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
C=[S[i%10]+B[i%12] for i in range(60)]
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def chain(old):
    day=date.fromisoformat(old["month_chain_start"])
    out={}
    anchor=date.fromisoformat(old["day_anchor"][0])
    for key,gz,n in old["month_chain"]:
        assert C[(day-anchor).days%60]==gz
        out[key]=(day,n,gz)
        day+=timedelta(days=n)
    assert [day.isoformat(),C[(day-anchor).days%60]]==old["expected_next"]
    out["next"]=(day,None,old["expected_next"][1])
    return out
def verify():
    d=read("jiashen-almanac-transition-2938-r1.json")
    old=read("jiashen-calendar-2863-r1.json")
    rows=chain(old)
    assert d["museum"]["catalogue_year"]==d["museum"]["cover_year"]=="順治元年"
    assert d["museum"]["web_image_caption"]!="順治元年"
    assert d["museum"]["directory_year"]=="順治元年甲申" and d["museum"]["directory_new_law"]
    assert [rows[str(i)][1] for i in range(1,4)]==d["museum"]["first_three_month_lengths"]
    assert rows["1"][2]==d["museum"]["first_day"]
    for key,gz in d["qing_months"]:
        assert rows[key][2]==gz
    for stamp,key,n,gz,role in d["computed_dates"]:
        day,length,first=rows[key]
        assert n>=1 and (length is None or n<=length)
        assert day+timedelta(days=n-1)==date.fromisoformat(stamp)
        assert C[(C.index(first)+n-1)%60]==gz
    start=rows["12"][0]
    end=rows["next"][0]
    assert (end-start).days==30
    assert start==date(1644,12,29) and end==date(1645,1,28)
    jan=[date(1645,1,1)+timedelta(days=i) for i in range(31)]
    count=sum(start<=x<end for x in jan)
    assert count==27
    for term,i,stamp,gz in d["pingqi"]:
        t,g,_,_=M["qi"](1645,i)
        assert t.isoformat()==stamp and g==gz
    c=d["ceremony"]
    a=date.fromisoformat(c["record"])
    assert a==date.fromisoformat(c["interpretation_same_day"])
    assert a+timedelta(days=1)==date.fromisoformat(c["interpretation_previous_day"])
    assert c["status"]=="UNRESOLVED"
    return dict(civil_dates=len(d["computed_dates"]),jiashen_january_days=count,pingqi=len(d["pingqi"]),ceremony_candidates=2)
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
