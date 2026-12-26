"""Recompute conditional month-day arithmetic from saved historical candidate bounds, not historical astronomy."""
from datetime import date, timedelta
from pathlib import Path
import hashlib, json
root=Path(__file__).resolve().parents[2]
d=json.loads((root / "study/data/cuiyan-theory-calendar-audit-2747-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root / p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"]
cycle=["甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12] for i in range(60)]
def calc(start,end,first,target):
    start,end=date.fromisoformat(start),date.fromisoformat(end)
    n=(end-start).days
    k=(cycle.index(target)-cycle.index(first))%60
    assert n in (29,30)
    return [n,k,(start+timedelta(days=k)).isoformat() if k<n else None]
for row in d["S_month_tests"]:
    assert calc(*row[3:7])==row[7:10],row[:3]
for row in d["M_month_tests"]:
    assert calc(*row[1:5])==row[5:8],row[0]
assert len(d["S_profiles"])==95
assert len(d["S_month_tests"])==81 and sum(bool(x[9]) for x in d["S_month_tests"])==65
assert len(d["M_month_tests"])==61 and sum(bool(x[7]) for x in d["M_month_tests"])==44
assert len(d["theory"]["rows"])==10
print("PASS: 142 conditional calendar computations, pinned inputs, 95 profiles and 10 theory anchors")
