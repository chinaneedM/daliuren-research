"""Research-only exact Datong mean qi and calendar witness comparison."""
from datetime import date, datetime, timedelta
from fractions import Fraction as F
from pathlib import Path
import json

S = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
C = [S[i % 10] + B[i % 12] for i in range(60)]
T = "冬至 小寒 大寒 立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪".split()
EPOCH = date(1280, 12, 21)
YEAR = F("365.2425")
PATH = Path(__file__).resolve().parents[1] / "data" / "datong-pingqi-2864-r1.json"

def qi(year, i):
    d = F("0.06") + (year-1281)*YEAR + i*YEAR/24
    civil = EPOCH + timedelta(days=d // 1)
    fraction = d % 1
    seconds = fraction*86400
    assert seconds.denominator == 1
    stamp = datetime.combine(civil, datetime.min.time()) + timedelta(seconds=int(seconds))
    cyc = (civil-date(2000, 1, 7)).days % 60
    alt = (F("55.0375")+(year-1384)*YEAR+i*YEAR/24) % 60
    assert alt == cyc+fraction
    hour = int(fraction*24)
    u = fraction*24-hour
    def label(k):
        return ("夜" if hour == 23 else "") + B[((hour+1)//2)%12] + ("初" if hour%2 else "正") + "初一二三四"[k] + "刻"
    last = label(int(u*F(25,6)))
    first = label(0 if u < F(1,25) else 1+int((u-F(1,25))*F(25,6)))
    return stamp, C[cyc], last, first

def general(t):
    opts = [(qi(y,i)[0], B[(1-i//2)%12], T[i]) for y in range(t.year-1,t.year+2) for i in range(0,24,2)]
    return max((r for r in opts if r[0] <= t), key=lambda r:r[0])

def verify(data=None):
    data = data or json.loads(PATH.read_text(encoding="utf-8"))
    counts = dict(total=0, clear=0, small_last=0, small_first=0, unresolved=0)
    for r in data["almanac_1594"]:
        stamp, day, last, first = qi(r["year"],r["index"])
        assert (stamp.isoformat(),day,last,first) == (r["computed_date"],r["computed_day"],r["small_last"],r["small_first"])
        counts["total"] += 1
        if r["grade"] == "clean":
            counts["clear"] += 1
            a = day == r["observed_day"] and last == r["observed_ke"]
            b = day == r["observed_day"] and first == r["observed_ke"]
            assert (a,b) == (r["small_last_match"],r["small_first_match"])
            counts["small_last"] += int(a)
            counts["small_first"] += int(b)
        else:
            counts["unresolved"] += 1
            assert r["small_last_match"] is None and r["small_first_match"] is None
    assert counts == data["almanac_counts"]
    hist = dict(total=0,pingqi_date_match=0,modern_date_match=0)
    for r in data["nanming_1644"]:
        p = qi(r["year"],r["index"])[0]
        old = date.fromisoformat(r["record_date"])
        assert p.isoformat() == r["pingqi"]
        a = (p.date()-old).days
        b = (datetime.fromisoformat(r["modern_reference"]).date()-old).days
        assert (a,b) == (r["pingqi_date_delta"],r["modern_date_delta"])
        hist["total"]+=1
        hist["pingqi_date_match"]+=int(a==0)
        hist["modern_date_match"]+=int(b==0)
    assert hist == data["nanming_counts"]
    for r in data["prior_case_comparison"]:
        start = datetime.fromisoformat(r["civil"])+timedelta(hours=2*B.index(r["hour"])-1)
        a,b = [general(t) for t in (start,start+timedelta(hours=2,microseconds=-1))]
        assert list(dict.fromkeys([a[1],b[1]])) == r["pingqi_generals"]
        assert (a[2],a[0].isoformat()) == (r["pingqi_last_term"],r["pingqi_last_term_stamp"])
        modern = list(dict.fromkeys(B[(10-int(x//30))%12] for x in r["modern_solar_endpoints"]))
        assert modern == r["modern_generals"]
    lichun = qi(1644,3)
    assert lichun[0].isoformat() == data["lichun_boundary"]["stamp"]
    assert lichun[1:3] == (data["lichun_boundary"]["day"],data["lichun_boundary"]["ke"])
    assert (lichun[0]-datetime.fromisoformat(data["lichun_boundary"]["shichen_start"])).total_seconds() == data["lichun_boundary"]["seconds_after_start"]
    return counts,hist

if __name__ == "__main__":
    print(verify())
