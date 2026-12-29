"""Xunqi in the four existing transcriptions. No imputation or selection by majority."""
from collections import Counter
from pathlib import Path
import runpy

P = runpy.run_path(str(Path(__file__).with_name("xunqi-position-2882-r1.py")))
R, Q, B, need, form = [P[k] for k in ("R", "Q", "B", "need", "form")]
TAGS = ("-", "1", "2", "3", "13", "23", "?")


def data():
    return R["read"]("xunqi-grid-2884-r1.json")


def mark(triple, target):
    if len(triple) != 3 or not set(triple) <= set(B):
        return "?"
    return "".join(str(j) for j, v in enumerate(triple, 1) if v == target) or "-"


def survey(tables):
    names = "".join(tables)
    need(names == "KTDF", "witness order")
    rule = P["data"]()["rule"]
    need(rule == "丑丑子子亥亥", "period rule")
    by_day = {day:rule[i//10] for i, day in enumerate(Q["CYCLE"])}
    keys = {day+str(j) for day in by_day for j in range(1,13)}
    need(len(keys) == 720 and all(set(t) == keys for t in tables.values()), "coverage")
    counts = {b: Counter() for b in [*names, "same"]}
    changes, comparison, hits = {}, Counter(), Counter()
    for k in sorted(keys):
        triples = [t[k] for t in tables.values()]
        marks = [mark(v, by_day[k[:2]]) for v in triples]
        for b, tag in zip(names, marks):
            counts[b][tag] += 1
        if "?" in marks:
            comparison["excluded"] += 1
        elif len(set(triples)) == 1:
            comparison["same"] += 1
            tag = marks[0]
            counts["same"][tag] += 1
            hits["present"] += tag != "-"
            hits["initial"] += "1" in tag
            hits["slots"] += triples[0].count(by_day[k[:2]])
        elif len(set(marks)) == 1:
            comparison["different_same_tag"] += 1
        else:
            comparison["different_tag"] += 1
            changes[k] = marks
    need(all(set(c) <= set(TAGS) for c in counts.values()), "unexpected repeated position")
    return ({b:[c[tag] for tag in TAGS] for b,c in counts.items()}, changes, comparison, hits)


def reverse(d):
    old = R["read"](d["tail_source"])
    need(d["reverse_source"] == old["raw_tail"]+"乙丙丁逆也" ==
         "又乙卯日干上寅丑子亥乙丙丁逆也", "keep the unpunctuated string")
    need(d["reverse_days"] == [s+"卯" for s in "乙丁己辛癸"], "day list")
    keys = {day+"2" for day in d["reverse_days"]}
    for b, t in R["TABLES"].items():
        need({k for k, v in t.items() if v=="丑子亥"} == keys, "reverse "+b)
    tops = [form(day,11)[1] for day in d["reverse_days"]]
    need("".join(u[0] for u in tops) == "卯午午酉子" and
         all(u[2:] == "寅丑" for u in tops), "shared third and fourth")
    need([day for day in Q["CYCLE"] if Q["analyze"](day+"2")["eligible"]=="丑"]
         == [day for day in Q["CYCLE"] if day in d["reverse_days"]], "independent candidates")
    need(tops[0]=="卯寅寅丑" and form("乙卯",10)[1]=="寅子丑亥" and
         R["table"]("乙卯3")==["亥酉未"]*3+["丑亥酉"], "upper versus sequence")
    opt = P["L"]["options"]
    alt = [seat for seat in B if opt("乙","卯",seat,11)[0][0]=="寅"]
    need(alt == ["卯"] and opt("乙","卯","卯",11)==("寅丑寅丑","丑"), "trial seat")
    day = d["other_heading"]
    need(day=="乙酉" and dict(old["jw43"])[day]==dict(old["na83"])[day]=="巳",
         "control heading")
    need([s for s in B if opt("乙","酉",s,1)[0][0]=="巳"]==["辰"], "forward control")
    return tops


def verify(d=None):
    if d is None:
        d = data()
    need(d["flag_order"]=="KTDF" and d["columns"]==
         ["无","仅初","仅中","仅末","初末","中末","不可比"], "column order")
    counts, changes, comparison, hits = survey(R["TABLES"])
    need(counts == d["expected"] and changes == d["disagreements"], "witness data")
    need(comparison == {"same":591,"different_same_tag":22,"different_tag":8,"excluded":99},
         "partitions")
    need(hits == {"present":148, "initial":53, "slots":151}, "count once per chart")
    for name, test in [("present",lambda t:t!="-"), ("initial",lambda t:"1" in t)]:
        actual = {k for k, tags in changes.items() if len(set(map(test,tags))) > 1}
        need(sorted(actual) == sorted(d["indicators"][name]), name)
    old = R["read"]("cuiyan-full-2851-r1.json")["result"]["edited"]
    shared = set(old) & set(changes)
    need(shared == {"甲申5","乙卯3","丁卯3","己卯3"}, "Yuan intersection")
    for k in shared:
        a,b,c,f = R["table"](k)
        need(a==b==c and old[k]==[f,f,a,"old"], "old/new "+k)
    need(R["table"]("乙丑5")==R["table"]("乙酉5")==["巳酉丑"]*2+["巳丑酉"]*2
         and "乙酉5" not in changes,"shared column but different decades")
    return dict(partition=dict(comparison), occurrences=dict(hits), reverse=reverse(d))


if __name__=="__main__":
    print(verify())
