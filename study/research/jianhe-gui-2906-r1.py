"""Ordered conjunction-pair controls; research only."""
import json
from pathlib import Path

S = "甲乙丙丁戊己庚辛壬癸"
DATA = Path(__file__).resolve().parents[1] / "data" / "jianhe-gui-2906-r1.json"

def ke(a, b):
    return (a//2+2)%5 == b//2

def relations(base, attack):
    b = tuple(S.index(x) for x in base)
    a = tuple(S.index(x) for x in attack)
    assert len(a)==len(b)==2
    assert (a[0]-a[1])%10==(b[0]-b[1])%10==5
    return [ke(a[i], b[i]) for i in range(2)]

def census():
    counts = dict(none=0,one=0,both=0,both_reversed_to_none=0)
    pairs = [S[i]+S[(i+5)%10] for i in range(10)]
    for b in pairs:
        for a in pairs:
            n=sum(relations(b,a))
            counts[("none","one","both")[n]]+=1
            if n==2:
                counts["both_reversed_to_none"]+=int(not any(relations(b,a[::-1])))
    return counts

def verify():
    d=json.loads(DATA.read_text(encoding="utf-8"))
    c=census()
    assert c==d["expected"]
    for case in d["controls"]:
        assert relations(case["base"],case["compare"])==case["expected"]
    return c

if __name__=="__main__":
    print(verify())
