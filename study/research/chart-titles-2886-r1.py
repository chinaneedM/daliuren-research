"""Separate a misordered pair, a shared minor title, a branch and a rule."""
from pathlib import Path
import runpy

C = runpy.run_path(str(Path(__file__).with_name("chart-order-2885-r1.py")))
R, Q, B, need, form = [C[k] for k in ("R", "Q", "B", "need", "form")]


def data():
    return R["read"]("chart-titles-2886-r1.json")


def assign(rows):
    # Here the five other stems are irrelevant. The six days with stem ji are fixed.
    days = set(B[1::2])
    fixed = {b for label, _ in rows if label != "三己" for b in label}
    ans = {}
    for label, triple in rows:
        choices = days-fixed if label=="三己" else label
        need(len(choices)==3 if label=="三己" else set(choices)<=days,"count heading")
        for b in choices:
            need(b not in ans, "duplicate title")
            ans[b] = triple
    need(set(ans)==days,"day coverage")
    return ans


def verify(d=None):
    if d is None:
        d = data()
    need(d["labels"]==["自任","自信","自信"], "heading, close and commentary")
    for k in ("己未1","甲寅4","己未9"):
        need(d["readings"][k] == R["table"](k),"original "+k)
    chain = dict(zip("未丑戌","丑戌未"))
    need("未"+chain["未"]+chain[chain["未"]]=="未丑戌", "punishment sequence")
    fu = {day+"1" for day in d["fu_days"]}
    fan = {day+"7" for day in d["fan_days"]}
    need(fu=={"丁未1","辛未1","己未1"} and fan=={"癸丑7","癸未7"}, "two sets")
    for k in fu:
        a = Q["analyze"](k)
        need(a["layer"]=="无" and a["lessons"][2][0]=="未" and
             Q["STEMS"].index(k[0])%2==1, "yin day no direct ke")
    for b,t in R["TABLES"].items():
        need({k for k,v in t.items() if v.startswith("未丑")} == fu|fan,"same opening")
        for k in fu|fan:
            final = "未" if k in fan else ("亥" if (k,b)==("己未1","D") else "戌")
            need(t[k]=="未丑"+final,"end under each heading")
    heads = d["heads"]
    for b in "KTD":
        need(["".join(row) for row in heads["KTD"]]==R["M"][b]["己亥"][1],"minor headings")
    left, right = (assign(heads[b]) for b in ("KTD","F"))
    need([v for k,v in heads["KTD"]]==[v for k,v in heads["F"]],"same sequence columns")
    changed = {b for b in left if left[b]!=right[b]}
    need(changed=={"未"} and left["酉"]==right["酉"]=="亥卯未","one day changes")
    for b in left:
        need(R["table"]("己"+b+"9")==[left[b]]*3+[right[b]],"match to table")
    a = Q["analyze"]("己未9")
    need(a["positions"]=="13" and a["eligible"]=="亥" and
         C["sequence"]("亥",4)==left["未"] and C["sequence"]("未",4)==right["未"],
         "both sequences can continue")
    edited = R["read"]("cuiyan-full-2851-r1.json")["result"]["edited"]
    need({k for k in edited if k[0]=="己" and k[2:]=="9"}=={"己卯9","己亥9"},
         "reassignment is not a Yuan revision")
    key,u,layer,_ = form("甲寅",9)
    need((key,u,layer)==("甲寅4","亥申亥申","无"),"special precondition")
    path = C["sequence"](u[0],1)
    text = path[-1]+u[0]*2
    need(path=="亥子丑" and text=="丑亥亥" and R["table"](key)==[text]*3+["亥丑丑"],
         "keep the figure apart from the prose")
    return {"fu":sorted(fu), "fan":sorted(fan), "minor_title":sorted(changed), "text":text}


if __name__=="__main__":
    print(verify())
