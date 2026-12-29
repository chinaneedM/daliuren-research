"""Test stems and movements using separately witnessed cells and a held-out triple."""
from pathlib import Path
import runpy

N = runpy.run_path(str(Path(__file__).with_name("no-ke-2880-r1.py")))
R, Q, B, need, form, move = [N[k] for k in ("R","Q","B","need","form","move")]


def data():
    return R["read"]("lianru-nine-2881-r1.json")


def options(stem,branch,seat,delta):
    # Override only the local placement, never the shared homes map.
    u = [move(seat,delta),move(seat,2*delta),move(branch,delta),move(branch,2*delta)]
    lo = [stem,u[0],branch,u[2]]
    thief = [a for a,b in zip(u,lo) if Q["over"](b,a)]
    pool = list(dict.fromkeys(thief or [a for a,b in zip(u,lo) if Q["over"](a,b)]))
    parity = [v for v in pool if B.index(v)%2 == Q["STEMS"].index(stem)%2]
    return "".join(u),"".join(parity or pool)


def verify(d=None):
    if d is None:
        d = data()
    p = d["parallel"]
    days = set(p["days"])
    need(len(days)==len(p["days"])==9 and p["sequence"]=="亥子丑", "parallel")
    need(d["jw43"]==d["na83"] and len(d["jw43"])==9 and
         set(dict(d["jw43"]))==days, "witness day list")
    shift = (B.index(p["general"])-B.index(p["hour"]))%12
    need(shift == 1, "hour")
    positions = []
    for k in Q["CYCLE"]:
        key,u,_,_ = form(k,shift)
        a = Q["analyze"](key)
        if a["eligible"]=="亥":
            positions.append(k)
    need(set(positions)==days, "independent candidates")
    for name,t in R["TABLES"].items():
        need(len(t)==720, "grid")
        hits = {k for k,v in t.items() if v==p["sequence"]}
        need(hits == {day+"12" for day in days}, "strict reading "+name)
    tried = {}
    for k,marks in d["jw43"]:
        key,u,_,_ = form(k,shift)
        a = Q["analyze"](key)
        need(a["layer"]=="贼" and a["eligible"]=="亥", "first")
        need((a["raw"],a["positions"]) ==
             (("申亥","14") if k=="丁酉" else ("亥","4" if k[1]=="酉" else "3")),
             "selection by position")
        projections = {}
        for g in marks:
            trial = (B.index(g)-B.index(Q["HOMES"][k[0]]))%12
            target = form(k,trial)[0]
            projections[g] = R["table"](target)
        tried[k] = u[0], projections
    hits = {k:"".join(c for c,v in pr.items() if v==[p["sequence"]]*4)
            for k,(_,pr) in tried.items()}
    need(all(hits[k]==g for k,(g,_) in tried.items() if k!="丁酉") and not hits["丁酉"],"matches")
    need({k:marks for k,marks in d["jw43"] if len(marks)>1} ==
         {"壬戌":"子亥","戊戌":"子午"}, "parallel marks")
    need(tried["丁酉"]==("申",{"午":["申未午"]*4}), "do not overwrite wu")
    need(tried["壬戌"][1]["亥"]==["亥戌未"]*4 and
         tried["戊戌"][1]["子"]==["子未寅"]*4, "other alternatives")
    possible = {b:options("辛","酉",b,shift) for b in B}
    upper = dict(d["jw43"])["辛酉"]
    matching = [b for b,(u,_) in possible.items() if u[0]==upper]
    need(matching==["戌"] and possible["戌"]==("亥子戌亥","亥")
         and possible["丑"]==("寅卯戌亥","亥"), "different courses can keep the start")
    other = Q["analyze"]("甲戌12")
    need(other["raw"]=="辰亥" and other["eligible"]=="辰" and
         R["table"]("甲戌12")==["辰巳午"]*4,"nearest excluded day")
    need(R["table"]("乙卯2")==["丑子亥"]*4 and
         form("乙卯",11)[1]=="卯寅寅丑" and form("乙卯",10)[1][0]=="寅" and
         set(R["table"]("乙卯3"))=={"亥酉未","丑亥酉"}, "separate final line")
    return dict(hits=hits, inferred=matching, initial_only=[b for b,(_,f) in possible.items()
                                                              if f=="亥"])


if __name__=="__main__":
    print(verify())
