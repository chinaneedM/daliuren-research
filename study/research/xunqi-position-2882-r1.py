"""Check what the label describes, independently of the diagram's initial branch."""
from collections import Counter
from pathlib import Path
import runpy

L = runpy.run_path(str(Path(__file__).with_name("lianru-nine-2881-r1.py")))
R, Q, B, need, form = [L[k] for k in ("R","Q","B","need","form")]


def data():
    return R["read"]("xunqi-position-2882-r1.json")


def place(k, triple, d):
    i = Q["CYCLE"].index(k)//10
    first = Q["CYCLE"][10*i]
    need(d["periods"][i]==first, "period")
    target = d["rule"][i]
    missing = set(B)-{day[1] for day in Q["CYCLE"][10*i:10*i+10]}
    return first,target,triple.index(target)+1,"".join(v for v in triple if v in missing)


def verify(d=None):
    if d is None:
        d = data()
    c = d["example"]
    need(d["periods"]==Q["CYCLE"][::10] and d["rule"]=="丑丑子子亥亥", "quoted mapping")
    need(c["claim"]=="旬奇发用" and c["first"]==c["triple"][0]=="亥","preserve text")
    recovered = [(day,j) for day in Q["CYCLE"] for j in range(12)
                 if form(day,j)[1]==c["upper"]]
    need(recovered==[("乙酉",1)], "diagram without caption")
    delta = (B.index(c["general"])-B.index(c["hour"]))%12
    need((c["day"],delta)==recovered[0] and (c["general"],c["hour"])==("申","未"),
         "caption")
    key = form(c["day"],delta)[0]
    a = Q["analyze"](key)
    need(a["positions"]=="4" and a["raw"]==c["first"] and
         a["ground"][c["first"]]==c["seat"]=="戌","lower over upper")
    need(R["table"](key)==[c["triple"]]*4,"triple")
    p = L["data"]()["parallel"]
    need(p["sequence"]==c["triple"] and
         (B.index(p["general"])-B.index(p["hour"]))%12==delta,"two captions")
    positions = {k:place(k,c["triple"],d) for k in p["days"]}
    totals = Counter(v[2] for v in positions.values())
    need(totals=={1:4,2:4,3:1} and positions[c["day"]]==("甲申","子",2,""),"not initial")
    need(positions["辛酉"]==("甲寅","亥",1,"子丑") and
         positions["癸酉"]==("甲子","丑",3,"亥"),"different empty branches")
    return positions


if __name__=="__main__":
    print(verify())
