"""Keep lists of dates distinct from lists of day and displacement pairs."""
from pathlib import Path
import runpy

R = runpy.run_path(str(Path(__file__).with_name("xiang-roles-check-r5.py")))
B, Q, need, form = R["B"], R["Q"], R["need"], R["form"]


def data():
    return R["read"]("wheel-relation-2876-r1.json")


def permutation(groups):
    order = {}
    for row in groups:
        for a,b in zip(row, row[1:]+row[0]):
            need(a not in order, "overlap")
            order[a]=b
    need(set(order)==set(order.values())==set(B),"all branches")
    return order


def relations(d):
    po = permutation(d["po"])
    xing = permutation(d["xing"])
    out = {}
    for first in B:
        second = R["move"](first,6)
        out[first] = (second,po[second],xing[first],po[first],xing[second])
    return out


def compare(d):
    sets = []
    for trip in (d["regular"],d["usual"],d["special"]):
        sets.append({name:{k for k,v in m.items() if v==trip} for name,m in R["TABLES"].items()})
    one,two,special = sets
    need(not any(special.values()), "no exception silently inserted")
    both = []
    for i,t in enumerate((one,two),6):
        shared = set.intersection(*t.values())
        need(len(shared)==10 and all(k.endswith(str(i)) for k in shared), "table totals")
        days = {k[:2] for k in shared}
        both.append(days)
        for name,keys in t.items():
            need(keys-shared == ({"乙巳7"} if i==7 and name=="K" else set()), "keep K")
        eligible = {day for day in Q["CYCLE"] if "卯" in Q["analyze"](day+str(i))["eligible"]}
        need(days==eligible, "candidate, not universal priority")
    return both


def verify(d=None):
    d = data() if d is None else d
    book = R["read"]("xiang-predicates-r4.json")["cart"]["lists"]
    image = R["load"]()["wheel"]
    need(d["one"] == book["six"] and d["two"] == book["seven"] == image["seven"],"lists")
    need([(i,a,b) for i,(a,b) in enumerate(zip(d["one"],image["six"],strict=True),1)
          if a!=b] == [(5,"己丑","己酉")], "fifth")
    need(d["label"] == book["raw_label"] and d["special"] == image["special"], "notes")
    m = d["early"]
    need(m["general"] is None and m["lists"] is None, "do not supplement M")
    diff = (B.index(m["upper"])-B.index(m["lower"]))%12
    need(diff==7 and R["move"](m["hour"],diff)=="亥", "inferred, not printed")
    need(form(m["case"],diff)[1]=="巳子申卯", "example")
    block = Q["CYCLE"].index(m["case"])//10*10
    empty = set(B) - {day[1] for day in Q["CYCLE"][block:block+10]}
    need(empty == {"辰","巳"} and not empty.intersection((m["upper"],m["lower"])) and
         set(d["regular"]) & empty == {"巳"}, "two signs vs three transmissions")
    first,second = compare(d)
    a,b = set(d["one"]+[d["examples"][0]]), set(d["two"]+[d["examples"][1]])
    need((len(a),len(b),a&b) == (10,9,set()), "do not count the repeated day twice")
    need((a-first,first-a,b-second,second-b)==({"辛巳"},{"癸卯"},set(),{"癸酉"}), "differences")
    need(first&second == {"癸卯","癸酉"} and len(first|second)==18, "two shared dates")
    need({x for x in Q["CYCLE"] if form(x,7)[1][2]=="卯"} ==
         {x for x in Q["CYCLE"] if x[1]=="申"}, "third lesson")
    need(all(form(x,7)[1][2]!="卯" for x in a|first|set(image["six"])), "no third")
    need(all(R["move"]("卯",i) != "戌" for i in (2,10)), "third ordinal")
    need(all(R["form"](x,7)[1].count("卯") == 0 for x in ("辛巳","己酉")), "absent branch")
    need(Q["analyze"]("癸酉6")["eligible"]=="卯亥", "do not claim unique initial")
    need(R["table"]("乙巳7")==["卯酉卯","巳亥巳","□□□","巳亥巳"], "exception")
    rel = relations(d)
    need(rel["卯"]==("酉","子","子","午","酉"), "competing operations")
    equal = "".join(z for z,(mid,p,x,_,_) in rel.items() if p==x)
    contrast = "".join(z for z,(mid,p,x,_,y) in rel.items() if mid==y and p!=x)
    need((equal,contrast)==("子丑寅卯","巳戌"), "future discriminators")
    for key,t in [("乙亥7","巳亥巳"),("乙未7","戌辰戌")]:
        need(R["table"](key)==[t]*4, "table baseline")
    day_break = permutation(d["po"])
    return dict(total_pairs=len(first)+len(second), distinct_days=len(first|second),
                joint=sorted(first&second), day_break_hits=sum(day_break[x[1]]=="子" for x in b),
                agree=equal, contrast=contrast)


if __name__ == "__main__":
    print(verify())
    print(relations(data()))
