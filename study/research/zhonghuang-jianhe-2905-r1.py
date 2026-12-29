"""Independent formal control for fixed-table initial/rebuild stem conjunctions.
Research only; does not implement any historical prediction rule.
"""
from pathlib import Path
import json

S = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
HOMES = "寅辰巳未巳未申戌亥丑"
DATA = Path(__file__).resolve().parents[1] / "data" / "zhonghuang-jianhe-2905-r1.json"

def origin(d):
    return 2 * (d % 5)

def pair(a, b):
    return (a-b) % 10 == 5

def census():
    counts = dict(total=0, both=0, neither=0, only_first=0, only_rebuild=0,
                  both_same_pair=0, both_different_pair=0,
                  mixed_first_sky_rebuild_earth=0, mixed_rebuild_sky_first_earth=0,
                  same_branch_cross_layer_combinations=0)
    for i in range(60):
        o=origin(i%10)
        for t in range(12):
            p=origin((o+t)%10)
            for g in range(12):
                for e in range(12):
                    u=(e+g-t)%12
                    fe,fu=(o+e)%10,(o+u)%10
                    re,ru=(p+e)%10,(p+u)%10
                    a,b=pair(fu,fe),pair(ru,re)
                    counts["total"]+=1
                    counts["both" if a and b else "only_first" if a else
                           "only_rebuild" if b else "neither"]+=1
                    if a and b:
                        counts["both_same_pair" if (fe,fu)==(re,ru) else "both_different_pair"]+=1
                    counts["mixed_first_sky_rebuild_earth"]+=int(pair(fu,re))
                    counts["mixed_rebuild_sky_first_earth"]+=int(pair(ru,fe))
                    if e==u:
                        counts["same_branch_cross_layer_combinations"]+=int(pair(fu,re))
                    assert a == b
    return counts

def verify_cases(cases):
    n=0
    for row in cases:
        d,t,g=S.index(row["day"][0]),B.index(row["hour"]),B.index(row["general"])
        o=origin(d)
        a=(o+t)%10
        p=origin(a)
        q=(g-t)%12
        z,b=B.index(HOMES[d]),B.index(row["day"][1])
        assert (S[o], S[a], S[p], q)==(row["origin_initial"],row["hour_stem"],
                                        row["origin_rebuild"],row["offset"])
        assert "".join(B[i%12] for i in (z+q,z+2*q,b+q,b+2*q))==row["upper"]
        for layer,e,u,es,us in row["edges"]:
            assert layer in ("initial","rebuild")
            ei,ui=B.index(e),B.index(u)
            v=o if layer=="initial" else p
            assert (ei+q)%12==ui
            assert (S[(v+ei)%10],S[(v+ui)%10])==(es,us)
            assert pair(S.index(es),S.index(us))
            n+=1
    return n

def verify():
    a=json.loads(DATA.read_text(encoding="utf-8"))
    c=census()
    assert c==a["expected"]
    assert verify_cases(a["cases"])==8
    return c

if __name__=="__main__":
    print(verify())
