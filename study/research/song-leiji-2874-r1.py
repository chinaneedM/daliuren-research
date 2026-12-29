"""Separate the song's explicit boundaries from two calendar proxies."""
from datetime import date, timedelta
from fractions import Fraction as F
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
P = runpy.run_path(str(HERE/"daquan-full-days-2871-r1.py"))
Q = runpy.run_path(str(HERE/"datong-pingqi-2864-r1.py"))
read, need, C = P["read"], P["need"], P["CYCLE"]


def source():
    return read("song-leiji-2874")


def figures(d):
    old = read("daquan-stations-2870")
    table = {r[0]:r for r in old["table"]}
    maximum = dict(zip(old["mansion_order"], old["numbered_degrees"], strict=True))
    song = {z:(m,k) for z,m,k in d["song"]}
    need(len(song) == len(d["song"]) == 12, "song")
    for (z,m,k), next_z in zip(d["ends"],"卯寅",strict=True):
        need(song[next_z] == (m,k+1) and P["B"][(P["B"].index(z)-1)%12] == next_z, "stop")
    differences, excess, before = [], [], []
    for z,_,_,_,m,n,term,a in d["leiji"]:
        need(table[z][4] == song[z][0] == m and term == table[z][1], "matching fields")
        if song[z][1] != n:
            differences.append((z,m,n,song[z][1]))
        if n > maximum[m]:
            excess.append((z,n,maximum[m]))
        if a != table[z][2]:
            before.append((z,a,table[z][2]))
    return differences, excess, before


def calendar(d):
    out = []
    for j, (z,t,n,h,_,_,up,k) in enumerate(d["leiji"]):
        i = (4+2*j)%24
        need(t == Q["T"][i] and up == Q["T"][i+1], "qi")
        elapsed = F(n)+F(h,12)
        remaining = Q["YEAR"]/24 - elapsed
        floor = remaining // 1
        possible = (floor, -(-remaining // 1))
        horizon = []
        for y,seq in zip((1524,1599),P["labels"](),strict=True):
            stamp = Q["qi"](y + (j >= 10),i)[0] + timedelta(days=n,hours=2*h)
            other,day,label = seq[j]
            need(z == other, "pair")
            daydiff = ((stamp.date()-date(2000,1,7)).days - C.index(day)+30)%60-30
            sec = daydiff*86400 + (stamp.hour-P["hour"](label))*3600 + stamp.minute*60 + stamp.second
            horizon.append((daydiff,sec))
        out.append((z,remaining,k,possible,k in possible,horizon))
    return out


def best_translation(rows, i):
    # A target hour [a,a+3600) contains the prediction + c iff c is in
    # [a-prediction,a-prediction+3600). A maximum is attained at a left endpoint.
    left = [-r[-1][i][1] for r in rows]
    return max(sum(a <= c < a+3600 for a in left) for c in left)


def verify(d=None):
    d = source() if d is None else d
    need("".join(x[0] for x in d["leiji"]) == P["ORDER"], "sequence")
    delta,excess,before = figures(d)
    need(delta == [("卯","氐",20,2)] and excess == [("卯",20,15)], "variant")
    need(before == [("酉",5,6),("未",7,5),("卯",2,1),("丑",7,6)], "before terms")
    c = calendar(d)
    missing = "".join(r[0] for r in c if not r[4])
    need(missing == "酉午巳子", "incompatible")
    stats = [(sum(r[-1][i][0] == 0 for r in c),
              sum(0 <= r[-1][i][1] < 3600 for r in c)) for i in range(2)]
    need(stats == [(0,0),(11,0)], "observed hours")
    maxima = [best_translation(c,i) for i in range(2)]
    need(maxima == [7,6], "one shift cannot fix a table")
    return dict(variants=delta, before=before, unavailable=missing, same_day_and_hour=stats,
                constant_shift_upper_bound=maxima)


if __name__ == "__main__":
    print(verify())
    for z, rem, k, options, ok, control in calendar(source()):
        print(z,round(float(rem),4),k,options,ok,control)
