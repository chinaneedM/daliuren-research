"""Test scope of names and annotations. Use observed diagram labels only."""
from collections import Counter
from pathlib import Path
import runpy

R = runpy.run_path(str(Path(__file__).with_name("xiang-roles-check-r5.py")))
B, S, Q = R["B"], R["S"], R["Q"]
form, over, need = R["form"], R["over"], R["need"]
TAGS = dict(贵="贵人", 阴="太阴", 后="天后", 六="六合")


def data():
    return R["read"]("xiang-conditions-r6.json")


def pools():
    days = [s for s in Q["CYCLE"] if Q["HOMES"][s[0]] == s[1]]
    pool = {}
    stages = Counter()
    for day in days:
        for d in range(12):
            key, u, direct, rel = form(day,d)
            if direct != "无":
                stages[direct] += 1
            elif d in (0,6):
                stages[d] += 1
            else:
                stages["ordinary"] += 1
                need(len(rel) <= 1, "remote cardinality")
                side = 0 if not rel else 1 if over(rel,day[0]) else 2
                pool[key] = (side, S.index(day[0])%2, u)
    return days, stages, pool


def observed(ex, d):
    page, day, general, hour, t, labels, item = ex
    key, u, direct, rel = form(day, (B.index(general)-B.index(hour)) % 12)
    need(direct == "无" and R["surveyed"]()[1][key] == (t,rel), "printed transmissions")
    need(len(t) == len(labels) == 3, "length")
    pairs = set(zip(t,labels))
    need(len(pairs) == len(set(t)), "one label per branch")
    names = {TAGS[c] for _,c in pairs}
    flags = (bool(names.intersection(d["main"])), bool(names.intersection(d["late"])),
             not rel, len(set(t)) == 1)
    return key, rel, flags, len(pairs)


def narrow(row):
    day, pos, branch, t = row
    opts = [form(day,i) for i in range(12) if form(day,i)[1][pos] == branch]
    no_direct = [o for o in opts if o[2] == "无" and o[0] in R["surveyed"]()[1]]
    need(len(no_direct) == 1 and R["surveyed"]()[1][no_direct[0][0]][0] == t, "resolve")
    return [(k,direct) for k,_,direct,_ in opts], no_direct[0][0]


def verify(d=None):
    if d is None:
        d = data()
    days, stages, pool = pools()
    need(set(days) == {"甲寅","庚申","己未","丁未","癸丑"}, "same place")
    need(stages == {"贼":22, "克":16, 0:4, 6:2, "ordinary":16}, "layers")
    need(set(pool) == set(R["surveyed"]()[1]), "same sample")
    parts = [[sum((s,p) == (i,j) for s,p,u in pool.values()) for j in (0,1)] for i in range(3)]
    need(parts == [[1,8],[3,1],[2,1]], "directed remote")
    need(d["main"] == ["天后","六合","玄武"] and d["late"] == d["main"]+["太阴"],
         "two separate contexts")
    obs = [observed(e,d) for e in d["examples"]]
    need(obs == [("甲寅4","申",(False,True,False,False),2),
                 ("丁未10","",(True,True,True,False),2),
                 ("己未11","亥",(True,True,False,True),1)], "different tests")
    simple = [narrow(n) for n in d["narrow"]]
    need(simple == [([("甲寅4","无")],"甲寅4"),
                    ([("丁未9","贼"),("丁未3","无")],"丁未3")], "two roots")
    need(R["table"]("丁未9") == ["亥卯未"]*4 and
         R["table"]("丁未3") == ["丑巳巳"]*4, "rejected root")
    need([R["form"]("丁未",i)[1] for i in (3,4,10)] ==
         ["戌丑戌丑","亥卯亥卯","巳卯巳卯"], "three inputs")
    return dict(sides=parts, figures=obs, short_examples=simple)


if __name__ == "__main__":
    print(verify())
