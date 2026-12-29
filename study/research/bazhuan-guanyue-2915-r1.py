"""Independent geometry checks; source-conditioned branches, not a production chart selector."""
from pathlib import Path
import json
B="子丑寅卯辰巳午未申酉戌亥"
S="甲乙丙丁戊己庚辛壬癸"
DATA=Path(__file__).resolve().parents[1]/"data"/"bazhuan-guanyue-2915-r1.json"

def same_seat_days(seats):
    return {S[i%10]+B[i%12] for i in range(60) if seats[i%10]==B[i%12]}

def geometry(day,general,hour,seat):
    o=(B.index(general)-B.index(hour))%12
    a,b=B.index(seat),B.index(day[1])
    edges=[(a,(a+o)%12),((a+o)%12,(a+2*o)%12),
           (b,(b+o)%12),((b+o)%12,(b+2*o)%12)]
    return "".join(B[u] for _,u in edges),len(set(edges))

def conditional_transmission(row):
    u,_=geometry(row["day"],row["general"],row["hour"],row["seat"])
    if row["rule"]=="bieze_yin":
        first=B[(B.index(row["day"][1])+4)%12]
    elif row["rule"]=="bazhuan_yang":
        first=B[(B.index(u[0])+2)%12]
    else:
        assert row["rule"] in ("bazhuan_yin","bazhuan_yin_conditional")
        first=B[(B.index(u[3])-2)%12]
    return first+u[0]*2

def verify():
    d=json.loads(DATA.read_text(encoding="utf-8"))
    s=d["standard_seats"]
    usual=same_seat_days(s)
    alt=same_seat_days(s[:7]+"丑"+s[8:])
    assert usual==set(d["source_lists"]["jicheng"])
    assert len(alt)==6 and alt==usual|{"辛丑"}
    assert set(d["source_lists"]["bingzhan"])==alt-{"癸丑"}
    for r in d["cases"]:
        assert geometry(r["day"],r["general"],r["hour"],r["seat"])==(r["uppers"],r["distinct_edges"])
        assert conditional_transmission(r)==r["triple"]
    assert [t for t in B if geometry("己未","酉",t,"未")[0]=="酉亥酉亥"]==d["matching_hour_for_recorded_edges"]
    return {"cases":len(d["cases"]),"same_seat_standard":sorted(usual),"same_seat_trial":sorted(alt)}
if __name__=="__main__":
    print(verify())
