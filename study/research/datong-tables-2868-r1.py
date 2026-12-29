"""Verify two tabulations separately, before testing the 1599 printed example."""
import json
import runpy
from decimal import Decimal as Dec
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = HERE.parent / "data/datong-tables-2868-r1.json"
M = runpy.run_path(str(HERE / "datong-annual-2866-r1.py"))
D = json.loads(M["D"].read_text(encoding="utf-8"))
W, S = "winter", "summer"


def read():
    return json.loads(PATH.read_text(encoding="utf-8"))


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def a(s, n):
    u, v, w = (5133200, 24600, 31) if s == W else (4870600, 22100, 27)
    return Dec(n * (u - v*n - w*n*n)) / 10000


def audit(d, s, strict=False):
    rows = d[s]
    last = 89 if s == W else 94
    need([r["index"] for r in rows] == list(range(last+1)), "index")
    need(rows[0]["acc"] == rows[-1]["add"] == "空", "empty slots")
    need(rows[-1]["day"] == ("八十八日 九十一" if s == W else "九十三日 七十一"),
         "preserve headings")
    need([r["index"] for r in rows if "□" in r.get("raw", "")] ==
         ([11] if s == W else [17,24,27]), "raw lacunae")

    def val(i, k):
        row = rows[i]
        if k == "acc" and i == 0:
            return Dec(0)
        if "□" in row[k] or (strict and k == row.get("field") and "□" in row["raw"]):
            return None
        return Dec(row[k])

    checks = {k: dict(exact=0, mismatch=[], indeterminate=[]) for k in ("add","acc","step")}
    for i, row in enumerate(rows):
        for k in ("add","acc","step"):
            if i == last and k == "step":
                continue
            item = checks[k]
            if k == "step":
                x, y, z = val(i, "add"), val(i, "acc"), val(i+1, "acc")
                if None in (x,y,z):
                    item["indeterminate"].append(i)
                elif z-y != x:
                    item["mismatch"].append([i, str(z-y-x)])
                else:
                    item["exact"] += 1
            else:
                if row[k] == "空":
                    item.setdefault("empty", []).append(i)
                    continue
                f = (a(s,i+1)-a(s,i) if k == "add" else a(s,i)).quantize(Dec(".0001"))
                got = val(i, k)
                if got is None:
                    item["indeterminate"].append([i, str(f)])
                elif got != f:
                    item["mismatch"].append([i,row[k],str(f),str(got-f)])
                else:
                    item["exact"] += 1
    return checks


def key(year, row):
    i, n = row["quarter"], row["days_after"]
    N = M["phase"](year)[1][i]
    return (W if i in (0,3) else S), (N-1-n if i in (1,3) else n)


def rate(d, s, k):
    x = F(d[s][k]["add"]) / 10000
    return 1+x if s == W else 1-x


def degree_test(d):
    starts, x = {}, Dec(0)
    for name, width in D["mansion_widths"]:
        starts[name] = x
        x += Dec(width)
    need("".join(r["general"] for r in d["printed"]) == "亥戌酉申未午巳辰卯寅丑子", "cycle")
    for r in d["printed"]:
        y, b = r["year"], r["general"]
        row = next(x for x in M["solve"](y,D) if x["general"] == b)
        need(row["days_after"] == r["n"], "days")
        s, k = key(y, row)
        add_rate = rate(d,s,k)
        need(row["raw_rate"] == add_rate, "daily motion before correction")
        unit = Dec(add_rate.numerator) / add_rate.denominator
        # Conditional consistency, no use of the calculated solar longitude.
        diff = starts[r["mansion"]] - starts[r["base"]]
        rebuilt = Dec(r["acc"]) - diff
        yield dict(branch=b, index=k, side=s, rate=unit,
                   rate_gap=Dec(r["rate"])-unit, from_acc=rebuilt,
                   degree_gap=Dec(r["degree"])-rebuilt,
                   from_mansion=diff+Dec(r["degree"]))


def accumulate_check(d):
    # SK1520: values printed to the displayed places, separate from 2866 fitted endpoints.
    offsets = ["4.632265", "1.68547305", "9.312897", ".2631845", "4.363551"]
    corrections = [".000104", ".000413", "-.000408", "-.00023", ".000242"]
    for j, r in enumerate(d["printed"]):
        i = [0,1,1,1,2,2,2,3,3,3,4,4][j]
        n, N, s = r["n"], [89,93,94,89,89][i], [W,S,S,W,W][i]
        total = a(s,N)-a(s,N-n) if i%2 else a(s,n)
        x = Dec(offsets[i]) + n + total*(1 if s == W else -1)/10000 + n*Dec(corrections[i])
        yield r["general"], x, Dec(r["acc"])-x


def verify(d=None):
    d = read() if d is None else d
    for s in (W,S):
        c, old = audit(d,s), d["checks"][s]
        need(all(c[k] == old["formula_comparison"][k] for k in ("add","acc")), "table")
        need(all(old[k] == v for k,v in c["step"].items()), "adjacent")
        st = audit(d,s,True)
        need([st[k]["exact"] for k in ("step","add","acc")] ==
             ([83,86,87] if s == W else [82,94,87]), "strict")
    all_keys = []
    for y in D["years"]:
        for row in M["solve"](y,D):
            pair = key(y,row)
            need(rate(d,*pair) == row["raw_rate"], "lookup")
            all_keys.append(pair)
    need(len(all_keys) == 84, "scope")
    rows = list(degree_test(d))
    gaps = ["".join(r["branch"] for r in rows if abs(r[k]) > Dec(".000001"))
            for k in ("rate_gap","degree_gap")]
    need(gaps == ["戌申子","亥戌卯丑"], "print diagnostics")
    need([b for b, _, dx in accumulate_check(d) if abs(dx) > Dec(".01")] ==
         ["卯","寅"], "accumulations")
    return dict(lookups=len(all_keys), distinct=len(set(all_keys)), discrepancies=gaps)


if __name__ == "__main__":
    print(verify())
    for r in degree_test(read()):
        print(" ".join(map(str, r.values())))
