"""Research only: keep source labels, day candidates, month changes and ingress separate."""
from datetime import date, datetime, timedelta
from itertools import product
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
Q = runpy.run_path(str(HERE / "datong-pingqi-2864-r1.py"))
B = Q["B"]
H = dict(zip(Q["S"], "寅辰巳未巳未申戌亥丑"))


def read(name="guide-month-2869"):
    path = HERE.parent / "data" / (name+"-r1.json")
    return json.loads(path.read_text(encoding="utf-8"))


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def shift(b, k):
    return B[(B.index(b)+k) % 12]


def forward(day, h, g):
    delta = (B.index(g)-B.index(h)) % 12
    return "".join(shift(b, delta*n) for b in (H[day[0]], day[1]) for n in (1,2))


def inverse(day, hour, upper):
    return [g for g in B if forward(day,hour,g) == upper]


def hidden(tables, yin, mode):
    # Input restricted to the day branch and time, and a conditional reading of the prose.
    possibilities = []
    for m, d in product(range(12), repeat=2):
        yang, shade = shift("亥",d), shift("亥",2*d)
        if shade != tables[yin][m]:
            continue
        if mode == "split" and yang != tables["day_death"][B.index("亥")]:
            continue
        if mode == "together" and shade != tables["month_death"][m]:
            continue
        possibilities.append((m+1,d,shift("酉",d),tables["month_pair"][m]))
    return possibilities


def term_pair(at):
    options = [(Q["qi"](y,i)[0], i) for y in (at.year-1,at.year,at.year+1)
               for i in range(1,24,2)]
    _, i = max(o for o in options if o[0] <= at)
    # minor cold is the start of month 12, start of spring is month 1.
    j = (i-3)//2 % 12
    return shift("寅",j), shift("亥",-j)


def rows():
    dates = read("jiashen-calendar-2863")["rows"]
    old = read("datong-pingqi-2864")["prior_case_comparison"]
    fixed = read("datong-annual-2866")["case_comparison"]
    need([r[0] for r in dates if not r[6]] == ["广陵原题","日晕原题"], "no civil day")
    for r,p,f in zip([r for r in dates if r[6]],old,fixed,strict=True):
        name, month, day, h, target, _, civil = r[:7]
        need(all((a["name"],a["civil"],a["hour"],a["expected"]) == (name,civil,h,target)
                 for a in (p,f)), "join")
        start = datetime.fromisoformat(civil) + timedelta(hours=2*B.index(h)-1)
        times = [start,start+timedelta(hours=2)-timedelta(seconds=1)]
        branches = [term_pair(t) for t in times]
        combine = lambda seq: "".join(dict.fromkeys(seq))
        mean = combine(Q["general"](t)[1] for t in times)
        need(list(mean) == p["pingqi_generals"] and r[10] == f["modern"] ==
             p["modern_generals"], "old controls")
        yield dict(name=name, date=civil, day=day, hour=h, target=target,
                   modern=combine(r[10]), mean=mean, star=combine(f["conditional_fixed"]),
                   civil_pair=shift("亥",1-int(month.split("-")[-1])),
                   build=combine(a for a,b in branches), pair=combine(b for a,b in branches))


def period(y):
    new_year = date(y,2,10)
    need(Q["C"][(new_year-date(2000,1,7)).days%60] == "丁丑", "lunar anchor")
    return new_year


def calendar(table):
    first = period(1641)
    out = []
    for lengths in product((29,30),repeat=3):
        residuals = []
        for i, (term,m,z,original) in enumerate(table,4):
            need(Q["T"][i] == term, "order of qi")
            t = Q["qi"](1641,i)[0].date()
            offset = (t-first).days - sum(lengths[:m-1]) + 1
            residuals.append((offset-z,offset-original))
        out.append((lengths,residuals))
    return out


def verify(d=None):
    d = read() if d is None else d
    t = d["branches"]
    for name, b, k in [("day_death","卯",1),("month_death","巳",1),
                       ("month_pair","亥",-1),("guide_yin","巳",-1)]:
        need(t[name] == "".join(shift(b,k*i) for i in range(12)), name)
    need(t["cunyan_yin"] == "巳卯寅丑子亥戌酉申未午辰", "do not normalize")
    need([i+1 for i,(a,b) in enumerate(zip(t["guide_yin"], t["cunyan_yin"]))
          if a == b] == [1], "yin variants")
    need([(o["name"],o["title_month"]) for o in d["observations"]] ==
         [("真定",3),("季大生",4),("广陵",1),("新安",1)], "source dates")
    y = d["yuanshou"]
    need(inverse(y["day"],y["hour"],y["upper"]) == [y["general"]] == ["子"] and
         forward(y["day"],y["hour"],t["month_pair"][0]) == "戌午申辰", "annotation")
    cases = {r["name"]:r for r in rows()}
    need(len(cases) == 9 and len(d["observations"]) == 4, "sample")
    for obs in d["observations"]:
        c = cases["广陵前邻" if obs["name"] == "广陵" else obs["name"]]
        need((c["day"],c["hour"],c["target"]) ==
             (obs["day"],obs["hour"],obs["recorded"]), "observation")
        if obs["name"] == "季大生":
            need(obs["upper"] is None, "no chart supplied here")
        else:
            need(inverse(c["day"],c["hour"],obs["upper"]) == [c["target"]], "four lessons")
    for k in ("guide_yin","cunyan_yin"):
        need(hidden(t,k,"split") == [(1,3,"子","亥")], "split")
        need(len(hidden(t,k,"yin_only")) == 12, "underidentified")
    need(hidden(t,"guide_yin","together") == [(1,3,"子","亥"),(1,9,"午","亥"),
                                               (7,0,"酉","巳"),(7,6,"卯","巳")], "together")
    pair = ["".join(cases[n][key] for n in ("真定","季大生"))
            for key in ("target","modern","mean","star","civil_pair","pair")]
    need(pair == ["酉酉","酉酉","酉酉","戌酉","酉申","酉申"], "two cases")
    need(cases["广陵前邻"]["pair"] == "子亥" and
         cases["广陵前邻"]["build"] == "丑寅", "within hour")
    need(forward("丁亥","酉","亥") == "酉亥丑卯", "negative")
    need((date.fromisoformat(cases["新安"]["date"]) - Q["qi"](1641,3)[0].date()).days
         == 13 and cases["新安"]["modern"] == "子亥", "label is not a timestamp")
    solutions = [(l,[x for x,y in results]) for l,results in calendar(d["table_1641"])
                 if all(y == 0 for x,y in results)]
    need(solutions == [((29,30,30),[2,2,2,2,2,2,1,1])], "conditional lengths")
    return dict(paired=pair, matching_lengths=solutions, controls=len(cases))


if __name__ == "__main__":
    print(verify())
    for case in rows():
        print(" ".join(case.values()))
