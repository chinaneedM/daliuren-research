"""Cross the printed twenty-six revisions with the four-table transmission roles."""
from pathlib import Path
import runpy

G = runpy.run_path(str(Path(__file__).with_name("xunqi-grid-2884-r1.py")))
R, Q, B, need, form = [G[k] for k in ("R","Q","B","need","form")]
W = runpy.run_path(str(Path(__file__).with_name("counting-limits-2844-r1.py")))


def data():
    return R["read"]("yuan-xunqi-2887-r1.json")


def effects(src):
    cells = {x["key"]: x for x in src["cells"]}
    edits = {x["key"]: x for x in src["edits"]}
    need(len(edits)==len(src["edits"])==26 and len({x["col"] for x in edits.values()})==20,
         "revision headings")
    outcomes = {}
    for k,e in edits.items():
        need(cells[k]["seq"]==e["seq"] and e["seq"]!=e["before"],"printed table "+k)
        target = G["P"]["data"]()["rule"][Q["CYCLE"].index(k[:2])//10]
        pair = tuple(G["mark"](e[f],target) for f in ("before","seq"))
        need(set(pair) <= {"-","1","2","3"}, "unresolved or repeated")
        outcomes[k] = pair
    return outcomes


def verify(d=None):
    if d is None:
        d = data()
    src = R["read"](d["name"])
    changes = effects(src)
    edit = {r["key"]:r for r in src["edits"]}
    moved = {k:x+y for k,(x,y) in changes.items() if x!=y}
    need(moved==d["changed"] and len(moved)==10,"ten effects")
    need([sum(v[i]!="-" for v in changes.values()) for i in range(2)]==[5,7],"in transmission")
    need([sum(v[i]=="1" for v in changes.values()) for i in range(2)]==[2,4],"initial")
    need(sum(("-" in v) and v[0]!=v[1] for v in changes.values())==8,"presence changes")
    need(sum(("1" in v) and v[0]!=v[1] for v in changes.values())==6,"initial changes")
    four = set(moved) & set(G["survey"](R["TABLES"])[1])
    need(four == set(d["agreement"]) and len(four)==4,"two comparisons")
    for k in moved:
        e = edit[k]
        need(R["table"](k) == ([e["seq"]]*3+[e["before"]] if k in four
                                 else [e["before"]]*4), "readings "+k)
    for stem in "乙丁己辛癸":
        key = stem+"卯3"
        a = Q["analyze"](key)
        need(a["eligible"]=="丑亥" and a["positions"]=="34","same pool")
        need(changes[key]=={"乙":("2","1"),"丁":("1","-"),"己":("1","-")}.get(
             stem,("-","-")),"five days")
        need(R["table"](key)==["丑亥酉" if stem=="癸" else "亥酉未"]*3+["丑亥酉"],
             "minor titles")
    for k in ("甲辰5","甲申5","丁卯3","己卯3","乙卯3","辛卯3","癸卯3"):
        a = Q["analyze"](k)
        inside = {x:len(W["walk"](a,x)[1]) for x in a["eligible"]}
        reference = "丁卯3" if k[1]=="卯" else "甲辰5"
        need(inside==d["examples"][reference] and
             all(inside[x]+(2 if x=="戌" else 1)==n for x,n in a["depths"].items()),"count bounds")
        need(a["depths"]==edit[k]["counts"] and edit[k]["seq"][0]==a["depth_after_parity"]
             and a["parity_first"]==edit[k]["before"][0],"record versus derivation")
    need(changes["甲辰5"]==("-","-") and changes["甲申5"]==("-","1"),"shared title")
    return moved


if __name__=="__main__":
    print(verify())
