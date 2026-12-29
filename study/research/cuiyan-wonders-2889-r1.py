"""A bounded comparison of two witnesses and five ledger transcriptions, not a chart rule."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("yimao-stems-2888-r1.py")))
R, Q, B, need, fixed, period = [H[k] for k in ("R","Q","B","need","fixed","period")]
TARGETS = ("乙丙丁","甲戊庚")


def data():
    return R["read"]("cuiyan-wonders-2889-r1.json")


def ledgers():
    a=R["read"]("tanyuan-transmissions-2845-r1.json")["cells"]
    b=R["read"]("tanyuan-full-table-2847-r1.json")["rows"]
    table={r["key"]:r["seq"] for r in a}
    need(len(a)==len(table)==179 and len(b)==541, "Y source sizes")
    for key,*_,last in b:
        need(key not in table and len(last)==2,"Y duplicate")
        table[key]=last[0]
    return {**R["TABLES"], "Y":table}


def groups(table):
    need(set(table)=={day+str(i) for day in Q["CYCLE"] for i in range(1,13)}, "grid keys")
    valid={k:v for k,v in table.items() if len(v)==3 and set(v)<=set(B)}
    return len(valid), [{k:seq for k,seq in valid.items() if set(f(k[:2],seq))==set(t)}
                        for f in (period,fixed) for t in TARGETS]


def pattern(key):
    over=Q["over"]
    return "".join("克" if over(a,b) else "贼" if over(b,a) else
                   "比" if Q["ELEMENTS"][a]==Q["ELEMENTS"][b] else "生"
                   for a,b in Q["analyze"](key)["lessons"])


def single(key):
    return sum(c in "贼克" for c in pattern(key))==1


def from_lessons():
    keep={}
    for day in Q["CYCLE"]:
        for j in range(1,13):
            k=day+str(j)
            a=Q["analyze"](k)
            for x in a["eligible"]:
                seq="".join(Q["advance"](x,i*a["delta"]) for i in range(3))
                if set(fixed(day,seq))==set(TARGETS[1]):
                    need(a["eligible"]==x,"multiple after parity")
                    keep[k]=seq
    return keep


def boundary(ex):
    prior=H["data"]()["cases"][-2:]
    first=[c for c in range(12) if all(fixed(k[:2],seq,c)==st for k,seq,_,st,*_ in prior)]
    second=[c for c in range(12) if all(set(fixed(k[:2],seq,c))==set(t)
            for t,m in zip(TARGETS,ex[2:]) for k,seq in m.items())]
    return first,second


def verify(d=None):
    if d is None:
        d=data()
    r=d["readings"]
    need([r[k] for k in ("N110","F155","digital","study")]==["丑亥子","丑子亥","丑子寅","丑子亥"]
         and r["N_note"]=="只此八課餘無例" and r["F_note"]=="只此八課餘勿例","witnesses")
    ex=d["examples"]
    need([len(i) for i in ex]==[4,0,4,4] and ex[0]["己卯2"]==r["study"],"printed lists")
    need(set(ex[0]) & set(ex[2])=={"己巳2"} and len(set(ex[2])|set(ex[3]))==8,"overlap")
    need(boundary(ex)==([2],[0,1]), "two sets of examples")
    others=d["outside"]
    need(set(others)=={"己丑10","壬辰5","壬申5"} and not set(ex[3])&set(others), "other three")
    seven={**ex[3],**others}
    need({k:pattern(k) for k in seven}==d["patterns"],"all four lessons before priority")
    need(from_lessons()=={k:v for k,v in seven.items() if k!="己丑10"}, "direct-only trial")
    need(Q["analyze"]("己丑10")["eligible"]=="" and
         all(Q["analyze"](k)["eligible"]=="子" for k in ("壬申5","壬辰5")), "initials")
    need({k for k in ex[2] if single(k)}=={"己巳2","己亥12"}, "separate positive control")
    need(pattern("辛酉9")!=pattern("己丑10") and
         fixed("辛酉","寅午戌")==fixed("己丑","午戌辰")=="庚甲戊", "same stem order")
    seen={}
    for name,table in ledgers().items():
        valid,rows=groups(table)
        seen[name]=[valid]+list(map(len,rows))
        expected=[dict(x) for x in ex]
        expected[3].update(others)
        if name=="T":
            for k in ("壬申12","戊辰2"):
                need(table[k]=="□□□","unassigned T")
                del expected[0][k]
        if name=="K":
            expected[0]["戊辰2"]="卯丑寅"
            expected[3].update({s+"11":"辰午戌" for s in Q["CYCLE"] if s[0]=="甲"})
        need(rows==expected, "full hit list "+name)
        need({k for k,v in rows[3].items() if set(v)==set("寅午戌")}==
             {k for k in rows[3] if single(k)}==set(ex[3]), "competing conditions "+name)
    need(seen==d["counts"],"denominators and counts")
    return seen


if __name__=="__main__":
    print(verify())
