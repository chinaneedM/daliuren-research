"""Read only historical labels. Test necessary conditions without fitted solar times."""
import json
from pathlib import Path


def read(name="daquan-full-days-2871"):
    return json.loads((Path(__file__).resolve().parents[1]/"data"/(name+"-r1.json"))
                      .read_text(encoding="utf-8"))


B = "子丑寅卯辰巳午未申酉戌亥"
S = "甲乙丙丁戊己庚辛壬癸"
CYCLE = [S[i%10]+B[i%12] for i in range(60)]
ORDER = "亥戌酉申未午巳辰卯寅丑子"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def labels():
    first = read("datong-holdout-2867")["readings"]
    a = [(z,r["ganzhi"],r["hour"]) for z,r in zip(ORDER,first,strict=True)]
    old = read("datong-annual-2866")["controls"]
    by = {r["general"]:(r["day"],r["ke"][:2]) for r in old if r["year"] in (1599,1600)}
    b = [(z,*by[z]) for z in ORDER]
    return a,b


def hour(x):
    need(len(x) == 2 and x[1] in "初正","initial or central hour")
    return (2*B.index(x[0]) - int(x[1] == "初"))%24


def evaluate(seq, amounts):
    # [h, h+1) for both endpoints. The difference has open ends.
    out = []
    for (z,day,x),(other,nxt,y) in zip(seq,seq[1:]):
        days = (CYCLE.index(nxt)-CYCLE.index(day))%60
        need(0 < days < 60, "date interval must be identifiable")
        center = days*24 + hour(y) - hour(x)
        lo,hi = center-1,center+1
        n = amounts[z]
        windows = {"floor":(24*n,24*n+24),"ceil":(24*n-24,24*n),
                   "nearest":(24*n-12,24*n+12)}
        results = {k:("no" if hi <= left or lo >= right else
                      "yes" if lo >= left and hi <= right else "open")
                   for k,(left,right) in windows.items()}
        out.append(dict(pair=z+other,listed=n,civil=days,lo=lo,hi=hi,
                        counted=[days-n,days+1-n,days-1-n],**results))
    return out


def describe(out):
    return dict(equal=[sum(x["counted"][i] == 0 for x in out) for i in range(3)],
                clocks={k:[sum(x[k]==v for x in out) for v in ("yes","open","no")]
                        for k in ("floor","ceil","nearest")})


def bands(row, minimum=8):
    x0, y0, x1, y1 = row["box"]
    need(len(row["counts"]) == y1-y0 and max(row["counts"]) <= x1-x0, "preview geometry")
    mask = [n >= minimum for n in row["counts"]]
    return sum(v and (i == 0 or not mask[i-1]) for i,v in enumerate(mask))


def compare_plates(d):
    old = read("daquan-stations-2870")
    h = d["H"]
    t = d["T"]
    need(h["degree_body"] == t["degree_body"] == old["numbered_degrees"], "numbered degrees")
    need([bands(r) for r in d["horizontal"]] == [2,3,2,3,3,3], "stroke check")
    need(t["odd"] == ["子","卯"] and t["order"] == "子亥戌酉申未午巳辰卯寅丑", "T")
    loc = [(6,i) for i in (9,10,11)]+[(7,i) for i in range(1,10)]
    for i,(x,y,k) in enumerate(zip(h["readings"],old["table"],loc,strict=True)):
        z = t["order"][i]
        target = [z,t["before"][i],z in t["odd"],t["degree"][i],t["days"][i]]
        need(tuple(x[:2]) == k and x[2:] == target, "H and T")
        need(x[2:6] == [y[0],y[2],y[3],y[5]], "other fields")
        need((x[6],y[6]) == (23,33) if z == "戌" else x[6] == y[6], "preserve 23/33")
    return {"D":{x[0]:x[6] for x in old["table"]}, "HT":{x[2]:x[6] for x in h["readings"]}}


def verify(d=None):
    amount = compare_plates(d if d is not None else read())
    need([sum(a.values()) for a in amount.values()] == [366,356], "two totals")
    out = {}
    for version, counts in amount.items():
        series = [evaluate(seq,counts) for seq in labels()]
        for rows in series:
            need(len(rows) == 11, "no fabricated year wrap")
            need(rows[7]["pair"] == "辰卯" and
                 (rows[7]["lo"],rows[7]["hi"]) == (761,763) and
                 all(rows[7][k] == "no" for k in ("floor","ceil","nearest")), "counterexample")
            need((rows[1]["lo"],rows[1]["hi"]) == (784,786), "Xu term")
        out[version] = [describe(rows) for rows in series]
    return out


if __name__ == "__main__":
    print(verify())
    for seq in labels():
        for r in evaluate(seq,compare_plates(read())["D"]):
            print(r["pair"],r["listed"],r["civil"],r["lo"],r["hi"],r["floor"],r["ceil"],r["nearest"])
