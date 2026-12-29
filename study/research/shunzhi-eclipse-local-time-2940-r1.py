"""Historical label and time-scale controls only; no production or prediction claim."""
from datetime import date,datetime,timedelta
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]/"data"
S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
G=[S[i%10]+B[i%12] for i in range(60)]
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def equal_minute(branch,half,ke,fen):
    assert half in ("初","正")
    assert 0<=ke<4 and 0<=fen<15
    return ((2*B.index(branch)-1+int(half=="正"))*60+15*ke+fen)%1440
def span(rows):
    a=[x["minute"] for x in rows]
    return max(a)-min(a)
def ganzhi(x):
    return G[(x-date(2000,1,7)).days%60]
def verify():
    d=read("shunzhi-eclipse-local-time-2940-r1.json")
    clock=d["clock"]
    assert clock["ke_per_day"]*clock["fen_per_ke"]==1440
    records=d["records"]
    e=d["expected"]
    assert len(records)==e["groups"]
    base=records[0]["minute"]
    assert base==e["beijing_minute"]==166
    for r in records:
        assert equal_minute(r["branch"],r["half"],r["ke"],r["fen"])==r["minute"]
        assert r["minute"]-base==r["offset_from_beijing"]
        assert B[((r["minute"]+60)//120)%12]==r["branch"]
    strict=[r for r in records if r["status"]=="READABLE"]
    assert len(strict)==e["strict_readable_groups"]
    assert span(records)==e["span_minutes"]==108
    assert span(strict)==e["strict_span_minutes"]==108
    changed=[r["place"] for r in records if r["branch"]!=records[0]["branch"]]
    assert changed==e["changed_branch_groups"]
    assert sum(r["minute"]!=base for r in records)==e["different_from_beijing_min"]
    v=d["official_calendar_products"]
    assert len(v["memorial"])==len(v["annals"])==6
    assert [x for x in v["memorial"] if x not in v["annals"]]+[x for x in v["annals"] if x not in v["memorial"]]==v["unresolved_term_pair"]
    c=d["date_control"]
    old=read("jiashen-calendar-2863-r1.json")
    assert old["expected_next"]==[c["new_year"],c["new_year_ganzhi"]]
    n=date.fromisoformat(c["new_year"])
    a=n+timedelta(days=c["reported_lunar_day"]-1)
    assert a.isoformat()==c["reported_night_day"]==c["catalog_date"]
    assert ganzhi(a)==c["reported_ganzhi"]
    b=a+timedelta(days=1)
    assert b.isoformat()==c["next_civil_day"] and ganzhi(b)==c["next_ganzhi"]
    td=datetime.fromisoformat(c["catalog_date"]+"T"+c["greatest_TD"])
    ut=td-timedelta(seconds=c["delta_t_s"])
    assert ut.isoformat()==c["computed_UT"]
    hypothetical=ut+timedelta(minutes=c["hypothetical_offset_minutes"])
    assert hypothetical.isoformat()==c["hypothetical_local"] and hypothetical.date()==b
    return dict(groups=len(records),strict_groups=len(strict),span_minutes=span(records),
                changed_branch_groups=len(changed),night_date_control=True)
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
