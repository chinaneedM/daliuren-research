"""D8 candidate time-window arithmetic; intentionally independent of frozen engine."""
from pathlib import Path
import json

S = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
DATA = Path(__file__).resolve().parents[1] / "data" / "tiandun-window-2890-r1.json"

def data():
    return json.loads(DATA.read_text(encoding="utf-8"))

def origin(s):
    return 2 * (S.index(s) % 5)

def fixed(s, b):
    return S[(origin(s) + B.index(b)) % 10]

def window(s, arrival):
    # Arrival is lifted same-day ordinal 0..11; not the sampled branch.
    if not isinstance(arrival, int) or not 0 <= arrival < 12:
        raise ValueError("arrival must be 0..11")
    start = arrival - (origin(s) + arrival) % 10
    return {B[(start + i) % 12]: S[i] for i in range(10)}

def row(day, branches):
    s = day[0]
    def read(t):
        tab = window(s,t)
        return "".join(tab.get(b,"—") for b in branches)
    return [day, branches, "".join(fixed(s,b) for b in branches),
            read(0), read(10-origin(s))]

def counts():
    n = dict(total=0, defined_equal=0, defined_different=0,
             undefined=0, same_arrival_equals_fixed=0)
    for d in range(60):
        s = S[d % 10]
        for a in range(12):
            tab = window(s,a)
            if tab[B[a]] == fixed(s,B[a]):
                n["same_arrival_equals_fixed"] += 1
            for b in B:
                n["total"] += 1
                key = ("undefined" if b not in tab else
                       "defined_equal" if tab[b] == fixed(s,b) else
                       "defined_different")
                n[key] += 1
    return n

def triple_for_one_window(s, a):
    tab = window(s,a)
    return {b for b,v in tab.items() if v in "甲戊庚"}

def verify(d=None):
    d = data() if d is None else d
    assert counts() == d["counts"]
    assert [row(x[0],x[1]) for x in d["vectors"]] == d["vectors"]
    for s in S:
        for a in range(12):
            t = window(s,a)
            assert len(t) == 10 and set(t.values()) == set(S)
            # For any single ten-step window, 甲戊庚 are at offsets 0,4,6.
            # A branch trine is an orbit of step 4; cannot contain offsets 0,4,6.
            q = triple_for_one_window(s,a)
            assert len(q) == 3
            assert not any(q == {B[(i+j*4)%12] for j in range(3)} for i in range(12))
    return counts()

if __name__ == "__main__":
    print(verify())
