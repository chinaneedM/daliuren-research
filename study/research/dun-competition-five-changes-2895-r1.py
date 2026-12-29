"""Formal comparison of stacked stem fields and a rejected five-change recurrence."""
import runpy
from collections import Counter
from pathlib import Path
import json

P = runpy.run_path(str(Path(__file__).with_name("three-dun-2893-r1.py")))
S,B,origin,earth,human = (P[k] for k in ("S","B","origin","earth","human"))
O = range(0,10,2)
DATA = Path(__file__).resolve().parents[1] / "data" / "dun-competition-five-changes-2895-r1.json"

def data():
    return json.loads(DATA.read_text(encoding="utf-8"))

def choice_census():
    out = {}
    for model in ("H0","H1"):
        c = Counter()
        for i in range(60):
            d = i%10
            day = S[d]+B[i%12]
            for t in B:
                for j,b in enumerate(B):
                    x = earth(day,b)
                    w = S[(origin(d)+j)%10]
                    v = human(day,t,b,model=="H1")
                    a = {S.index(s) for s in (x,w,v) if s is not None}
                    # All three models attach a stem of the branch's parity.
                    assert all(s%2==j%2 for s in a)
                    rel = {(s//2-d//2)%5 for s in a}
                    assert len(a)==len(rel)
                    c["total"] += 1
                    c["stems_"+str(len(a))] += 1
                    c["relations_"+str(len(rel))] += 1
                    support = bool(rel & {0,4})
                    control = 3 in rel
                    c["has_same_or_generates_day"] += int(support)
                    c["has_overcomes_day"] += int(control)
                    c["both_support_and_control"] += int(support and control)
                    c["xun_missing"] += int(x is None)
                    c["xun_present_multiple_relations"] += int(x is not None and len(rel)>1)
        out[model] = dict(c)
    return out

def transition(o,t):
    return origin((o+t)%10)

def orbit(start,t):
    a = []
    while start not in a:
        a.append(start)
        start = transition(start,t)
    assert start==a[0]
    return a

def targets(d,o):
    return "".join(b for i,b in enumerate(B) if (o+i)%10==d)

def voids(day):
    return "".join(b for b in B if earth(day,b) is None)

def sequence(day,hour,n):
    a = [origin(S.index(day[0]))]
    for _ in range(n-1):
        a.append(transition(a[-1],B.index(hour)))
    return a

def seed_census():
    c = Counter()
    for t in range(12):
        assert sorted(transition(o,t) for o in O) == list(O)
        assert sorted(len(orbit(o,t)) for o in O) == [1,4,4,4,4]
        for d in range(60):
            c["fixed" if len(orbit(origin(d%10),t))==1 else "cycle4"] += 1
    return dict(c)

def void_census():
    c = Counter()
    for i in range(60):
        d = i%10
        day = S[d]+B[i%12]
        v = voids(day)
        lens = sorted(sum(b not in v for b in targets(d,o)) for o in O)
        assert lens in ([1]*5,[0,1,1,1,2])
        c["unique5" if lens==[1]*5 else "one_empty_one_double"] += 1
    return dict(c)

def verify():
    d = data()
    a = choice_census()
    assert a == d["counts"]
    it = d["iteration"]
    sc,vc = seed_census(),void_census()
    assert sc==it["seed_census"] and vc==it["void_census"]
    g = it["gui"]
    seq = sequence(g["day"],g["hour"],5)
    assert "".join(S[o] for o in seq)==g["iterated_origins"]
    assert "".join(S[(o+B.index(g["hour"]))%10] for o in seq)==g["iterated_hour_stems"]
    assert [targets(9,o) for o in seq]==g["target_candidates"]
    assert all(b in targets(9,S.index(o)) for b,o in zip(g["source_branches"],g["source_origins"]))
    assert g["source_origins"][:4]==g["iterated_origins"][:4]
    assert g["source_origins"][4]!=g["iterated_origins"][4]
    assert "".join(P["earth_under_heaven"](b,g["month_general"],g["hour"]) for b in g["source_branches"])==g["source_under"]
    assert voids(g["day"])==g["first_xun_void"]
    assert earth("癸酉","辰")=="戊" and earth("甲戌","辰")=="庚"
    j = it["jia"]
    assert "".join(S[o] for o in sequence(j["day"],j["hour"],5))==j["iterated_origins"]
    assert len(set(j["source_branches"]))==5 and voids(j["day"])==j["xun_void"]
    return a,sc,vc

if __name__ == "__main__":
    print(verify())
