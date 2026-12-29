"""Formal comparison of rounded early/late station tables; not an astronomical reconstruction."""
from pathlib import Path
import json
from fractions import Fraction as F
BASE=Path(__file__).resolve().parents[1]/"data"
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def contrast(old,new):
    d=[b-a for a,b in zip(old,new,strict=True)]
    mn,mx=min(d),max(d)
    candidates=[F(k)+F(sign,2) for k in d for sign in (-1,1)]
    return {"diff":d,"range":[mn,mx],"common_floor_shift_open_interval":[mx-1,mn+1],
            "best_integer":max(d.count(k) for k in d),
            "best_free_phase":max(sum(abs(x-c)<1 for x in d) for c in candidates)}
def verify():
    a=read("solar-station-early-late-2919-r1.json")
    b=read("cross-art-solar-stations-2916-r1.json")
    assert a["order"]==b["order"]
    old_text=(BASE.parent.parent/a["old_source"]).read_text(encoding="utf-8")
    for v in a["older"].values():
        assert "["+",".join(map(str,v))+"]" in old_text
    new={"W":b["wy_days"],"M":b["sanming_time_days"],"C":b["sanming_chen_days"]}
    out={y+"-"+x:contrast(v,w) for x,v in a["older"].items() for y,w in new.items()}
    assert out==a["comparisons"]
    assert all(v["common_floor_shift_open_interval"][0]>=v["common_floor_shift_open_interval"][1] for v in out.values())
    assert all(min(v["diff"])>0 for k,v in out.items() if k.startswith(("W-","M-")))
    return out
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
