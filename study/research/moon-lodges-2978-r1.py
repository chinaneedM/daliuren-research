"""Test two monthly starts, an omitted lodge and six possible double days.
Historical arithmetic only. A synthetic day 30 is not a calendar assertion.
"""
import itertools

HOUSES = (("辰","角亢"), ("卯","氐房心"), ("寅","尾箕"), ("丑","斗牛"),
          ("子","女虚危"), ("亥","室壁"), ("戌","奎娄"), ("酉","胃昴毕"),
          ("申","觜参"), ("未","井鬼"), ("午","柳星张"), ("巳","翼轸"))
BELT = "".join(x for _,x in HOUSES)
HOUSE = {x:b for b,row in HOUSES for x in row}
STAY = "奎张井翼氐斗"
FIRST = "室奎胃毕参鬼张角氐心斗虚"
JANUARY = "室壁奎奎胃昴毕觜参井井鬼柳星张"
# Positive dates in 四库本卷七, L279/281/283/285. Month 5 子 and month 10 卯
# are ambiguous unpunctuated readings. Skip both cells by default.
DATES = {
 "午": ((14,15,16),(12,13,14),(9,10,11),(7,8,9),(5,6,7),(2,3,4),(1,2),
       (26,27,28),(25,26,27),(22,23,24),(19,21),(15,16,17)),
 "酉": ((6,7,8),(4,5,6),(1,2,3),(1,),(29,30),(26,27,28),(23,24,25),
       (18,19,20),(26,27,28),(14,15,16),(11,12,13),(8,9,10)),
 "子": ((30,),(28,29,30),(26,27,28),(24,25,26),(19,20,22),(23,24),
       (26,27,28),(11,12,13),(9,10),(6,7,8),(3,4,5),(1,2)),
 "卯": ((22,23,24),(21,22,23),(18,19,20,21),(16,17,18),(14,15,16,17),
       (11,12,13,14),(8,9,10,11),(3,4,5,6),(1,2,3,4),(1,30),
       (27,28,29),(24,25,26,27))
}
UNCERTAIN = {("子",5), ("卯",10)}


def month(m, tenth="心", omit=False, stay=STAY, days=30):
    if not 1 <= m <= 12 or tenth not in ("心","尾") or days not in (29,30):
        raise ValueError("bad month, tenth start, or month length")
    first = tenth if m == 10 else FIRST[m-1]
    ring = "".join(s*(1+int(s in stay)) for s in BELT if not (omit and s=="娄"))
    pos = ring.index(first)
    return "".join(ring[(pos+i)%len(ring)] for i in range(days))


# Separate witness: DLR-SRC-0042 vol. 9, L1272, 1279, 1283.
V9 = dict(DATES)
V9["午"] = DATES["午"][:10] + ((19,20,21),) + DATES["午"][11:]
V9["子"] = DATES["子"][:4] + ((19,20,21),) + DATES["子"][5:]


def collisions(table):
    found = {}
    for b, rows in table.items():
        for m, row in enumerate(rows, 1):
            for d in row:
                found.setdefault((m,d), []).append(b)
    return {k:tuple(v) for k,v in found.items() if len(v)>1}


def compare(tenth="心", omit=False, stay=STAY, days=30, skip=UNCERTAIN, table=DATES):
    houses = ["".join(HOUSE[s] for s in month(m,tenth,omit,stay,days)) for m in range(1,13)]
    for b, rows in table.items():
        for m, row in enumerate(rows,1):
            if (b,m) in skip:
                continue
            printed = {d for d in row if d <= days}
            actual = {d for d,h in enumerate(houses[m-1],1) if h == b}
            yield (b,m), printed, actual


def tally(*args, **kwargs):
    rows = list(compare(*args, **kwargs))
    return (sum(len(p&a) for _,p,a in rows), sum(len(p) for _,p,a in rows),
            sum(len(a-p) for _,p,a in rows), sum(p==a for _,p,a in rows),
            sum(p<=a for _,p,a in rows), len(rows))


def variants(days=30, skip=UNCERTAIN, table=DATES):
    for tenth,omit in itertools.product("心尾",[False,True]):
        for r in range(7):
            for subset in itertools.combinations(STAY,r):
                args = tenth,omit,"".join(subset)
                yield args,tally(*args,days=days,skip=skip,table=table)


if __name__=="__main__":
    for omit, tenth in itertools.product([False,True],"心尾"):
        print(tenth,omit,tally(tenth,omit),month(10,tenth,omit))
    for k,p,a in compare():
        if not p<=a:
            print(k,sorted(p),sorted(a))
    print("overlap",collisions(DATES),collisions(V9))
    for days, (table, skip) in itertools.product([29,30],[(DATES,UNCERTAIN),(V9,set())]):
        recs=list(variants(days,skip,table))
        for i in (0,3,4):
            peak = max(v[i] for _,v in recs)
            top=[(k,v) for k,v in recs if v[i]==peak]
            print(days,len(skip),i,len(top),top[:3])
