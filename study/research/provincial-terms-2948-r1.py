"""Cross-year controls for 2948–49. No production time or chart calculation."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
A = runpy.run_path(str(HERE / "provincial-terms-2946-r1.py"))
D = json.loads((HERE.parent / "data/provincial-terms-2948-r1.json").read_text(encoding="utf-8"))
T = D["wyg_638_108_110"]


def obs(year, term, anchor, *, blank_zero=False):
    if year not in ("q31", "q43"):
        raise ValueError("requires fully specified clock rows")
    grid = D[year]
    tab = {p: A["clock"](v, blank_zero=blank_zero)
           for p, v in zip(grid["columns"], grid[term], strict=True)}
    base = tab[anchor]
    if base is None:
        raise ValueError("unread reference")
    return {p: t - base for p,t in tab.items() if t is not None}


def residue(row):
    if not row or any(type(v) != int or not 0 <= v < 15 for v in row):
        raise ValueError(row)
    return [(v-row[0]) % 15 for v in row]


def offsets(table=T):
    """Pairs in signed seconds. First from angles, second from the time column."""
    return {p: A["converted"]([*row, 0]) for p, row in table.items()}


def exceptions(limit=30):
    return {p: time-angle for p,(angle,time) in offsets().items()
            if abs(time-angle) > limit}


def nearest_minute_candidates(delay):
    # Whole arcminutes, nonnegative. Strict bound excludes ambiguous exact ties.
    if type(delay) != int or delay < 0:
        raise ValueError(delay)
    return [m for m in range(max(0,15*delay-8),15*delay+9) if abs(4*m-60*delay)<30]


def align(observed, anchor):
    """No substitution of 江苏 for 江南, or splitting of a printed joint row."""
    direct = {"顺天府": 0, **{p: s//60 for p,(_,s) in offsets().items()}}
    return {p: x-(direct[p]-direct[anchor]) for p,x in observed.items()
            if p in direct and p != anchor}


if __name__ == "__main__":
    for term in ("夏至", "小暑", "小雪"):
        row = obs("q31", term, "顺天府")
        print("丙戌", term, row, "通考时刻列同名项残差", align(row, "顺天府"))
    print("戊子小雪分位候选，模15", residue(D["q33"]["小雪分位候选"]))
    print("戊戌雨水可读差", obs("q43","雨水","福建"))
    print("戊戌雨水仅假设空位为零", obs("q43","雨水","顺天府",blank_zero=True))
    for p,(a,b) in offsets().items():
        print(p, "角值折时秒", a, "书载时秒", b, "书载减角值", b-a)
    print("误差超过半分、超过一分", exceptions(), exceptions(60))
    print("整分读数3分容许的角分",nearest_minute_candidates(3))
