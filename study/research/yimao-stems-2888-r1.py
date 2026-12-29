"""Compare explicit examples before trying to infer a stem at the branch boundary."""
import runpy
from pathlib import Path

G = runpy.run_path(str(Path(__file__).with_name("xunqi-grid-2884-r1.py")))
R, Q, B, need, form = [G[k] for k in ("R","Q","B","need","form")]
S = Q["STEMS"]


def data():
    return R["read"]("yimao-stems-2888-r1.json")


def period(day, seq):
    start = (Q["CYCLE"].index(day)//10)*10
    m = {s[1]:s[0] for s in Q["CYCLE"][start:start+10]}
    need(set(seq)<=set(B) and len(m)==10, "cyclic branches only")
    return "".join(m.get(x,"空") for x in seq)


def fixed(day, seq, cut=0):
    # Only zero is the standard twelve places tested here. Other cuts are trials.
    need(day in Q["CYCLE"] and 0<=cut<12, "day or origin")
    return "".join(S[(2*S.index(day[0])+cut+(B.index(a)-cut)%12)%10] for a in seq)


def adjacent(day, seq):
    need(len(seq)==3, "three positions")
    n, m, z = map(B.index, seq)
    delta = (m-n)%12
    need(delta in (1,11) and (z-m)%12==delta, "not a consecutive triple")
    step = 1 if delta==1 else -1
    j = S.index(fixed(day,seq[0]))
    return "".join(S[(j+step*i)%10] for i in range(3))


def verify(d=None):
    if d is None:
        d=data()
    need(d["image_variant"]=={"J27":"辛巳日初傳甲子加戌","G56":"辛巳日干上午初傳甲午加戌"},
         "distinct image readings")
    cases=d["cases"]
    need([r[0] for r in cases]==["己卯2","己巳2","壬申12","戊辰2","辛巳5","己酉12"], "six days")
    need([r[2] for r in cases]==["旬"]*4+["五子"]*2 and
         [r[3] for r in cases]==["丁丙乙","丁丙乙","乙丙丁","丁丙乙","甲庚戊","乙丙丁"],
         "printed group and order")
    fail=[]
    for k,seq,method,printed,x,w in cases:
        day=k[:2]
        need(R["table"](k)[2:]==[seq,seq], "D and F "+k)
        need((period(day,seq),fixed(day,seq))==(x,w), "two methods "+k)
        if (x if method=="旬" else w)!=printed:
            fail.append(k)
    need(fail==["己酉12"],"single discrepancy")
    need(R["table"]("戊辰2")[:2]==["卯丑寅","□□□"] and R["table"]("壬申12")[1]=="□□□"
         and period("戊辰","卯丑寅")=="丁乙丙","independent charts")
    need(form("己卯",11)[1]=="午巳寅丑" and Q["analyze"]("己卯2")["positions"]=="4",
         "Jimao fourth lesson")
    need(form("辛巳",8)[1]=="午寅丑酉" and B[(B.index("戌")+8)%12]=="午"
         and fixed("辛巳","子午")=="戊甲", "Xin-si check")
    days=G["data"]()["reverse_days"]
    G["reverse"](G["data"]())
    need(d["mao"]==[[v,period(v,"丑子亥"),fixed(v,"丑子亥"),adjacent(v,"丑子亥")]
                    for v in days], "five Mao days")
    need([[r[0] for r in d["mao"] if r[col]=="丁丙乙"] for col in [1,2,3]]
         ==[["己卯"],[],["乙卯"]],"three inverse questions")
    need(all(fixed("乙卯","丑子亥",i)!="丁丙乙" for i in range(12)), "cut trial")
    need(adjacent("己酉","亥子丑")=="乙丙丁" and adjacent("己卯","丑子亥")=="乙甲癸",
         "continuing off the table")
    return fail


if __name__=="__main__":
    print("fixed-table discrepancy",verify())
