"""Research-only earth extension and competing human-dun anchors."""
from collections import Counter
from pathlib import Path
import json

S = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
G = ("贵人","螣蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴","天后")
DATA = Path(__file__).resolve().parents[1] / "data" / "three-dun-2893-r1.json"

def data():
    return json.loads(DATA.read_text(encoding="utf-8"))

def day_index(day):
    return next(i for i in range(60) if S[i%10]+B[i%12] == day)

def earth(day, branch, extend=False):
    n = day_index(day)
    k = (B.index(branch)-(n-n%10))%12
    return S[k%10] if extend or k<10 else None

def origin(stem_index):
    return 2*(stem_index%5)

def human(day, hour, query, actual_hour_anchor=False):
    first = origin(S.index(day[0]))
    anchor = (first + B.index(hour))%10 if actual_hour_anchor else first
    return S[(origin(anchor)+B.index(query))%10]

def general_at(heaven, noble, direction):
    return G[((B.index(heaven)-B.index(noble))*direction)%12]

def heaven_on_earth(earth_branch, month_general, hour):
    return B[(B.index(earth_branch)+B.index(month_general)-B.index(hour))%12]

def earth_under_heaven(heaven, month_general, hour):
    return B[(B.index(heaven)-B.index(month_general)+B.index(hour))%12]

def census():
    ec = Counter()
    hc = Counter()
    qc = Counter()
    for i in range(60):
        day = S[i%10]+B[i%12]
        for a in B:
            v,w = earth(day,a),earth(day,a,True)
            ec["same" if v==w else "extension" if v is None else "different"] += 1
            eq = human(day,a,"子") == human(day,a,"子",True)
            hc["equal" if eq else "different"] += 1
            for q in B:
                eq = human(day,a,q) == human(day,a,q,True)
                qc["equal" if eq else "different"] += 1
    ec.setdefault("different",0)
    return dict(ec),dict(hc),dict(qc)

def verify(d=None):
    d = data() if d is None else d
    ec,hc,qc = census()
    e = d["earth_example"]
    assert "".join(earth(e["day"],b) or "—" for b in B) == e["xun"]
    assert "".join(earth(e["day"],b,True) for b in B) == e["extended"]
    assert ec == e["counts"]
    l = d["leiji"]
    for b,field in (("寅","computed_yin"),("亥","computed_hai")):
        assert earth(l["xun"],b,True)+b == l[field]
    assert l["read_hour"] != l["read_result"][1] and l["status"].endswith("NOT_EMENDED")
    h = d["human_example"]
    assert earth_under_heaven(h["noble_heaven"],h["general"],h["hour"]) == h["noble_earth"]
    assert general_at("子",h["noble_heaven"],h["orientation"]) == h["heaven_zi_general"]
    assert general_at(heaven_on_earth("子",h["general"],h["hour"]),h["noble_heaven"],h["orientation"]) == h["earth_zi_general"]
    assert earth_under_heaven("子",h["general"],h["hour"]) == h["heaven_zi_earth"]
    assert heaven_on_earth("子",h["general"],h["hour"]) == h["earth_zi_heaven"]
    assert S[origin(S.index(h["day"][0]))] == h["first_zi"]
    for v in (False,True):
        assert human(h["day"],"子","子",v) == h["second_zi"]
        assert human(h["day"],"子","酉",v) == h["noble_stem"]
    c = d["human_competing"]
    assert hc == c["day_hour_counts"] and qc == c["query_counts"]
    for stem in S:
        day = next(S[i%10]+B[i%12] for i in range(60) if S[i%10]==stem)
        assert "".join(a for a in B if human(day,a,"子")==human(day,a,"子",True)) == c["equal_hours"]
    return ec,hc,qc

if __name__ == "__main__":
    print(verify())
