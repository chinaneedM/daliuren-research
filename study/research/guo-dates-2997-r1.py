"""Event windows and withheld months for the comparison of Guo and Wang."""
from pathlib import Path
import runpy

def read(name):
    return runpy.run_path(str(Path(__file__).with_name(name+"-r1.py")))

S = read("shenyang-days-2995")
W = read("wuyun-six-2991")
label = W["label"]
# Shenyang diary: months 3 (second start) to 7. Use the actual day numbers.
MONTHS = [{6:"丁酉",7:"戊戌",29:"庚申",30:"辛酉"},{1:"壬戌",29:"庚寅"},
          {1:"辛卯",3:"癸巳",4:"甲午"},{1:"辛酉",28:"戊子",29:"己丑"},{1:"庚寅",3:"壬辰"}]
CONTROL = ["壬午","壬子","辛巳","辛亥","庚辰"]
# Qing annals 53–55. Independent dates in the stem-branch cycle.
GZ = ("戊寅","丁未","丁丑","丙午","丙子","丙午","乙亥")


def series(anchors=GZ):
    first = W["starts"]()[0]
    if label(first)[1]!=anchors[0]:
        raise ValueError("first month mismatch")
    out = [first]
    for day in anchors[1:]:
        d = out[-1]
        out.append(W["identify"](day,(d+29,d+30)))
    return out


def elapsed():
    a,_,_,_,_,lo,end = series()
    return lo-(a+14),end-1-(a+14)


if __name__=="__main__":
    days = series()
    print("month starts",[label(t)[:2] for t in days])
    print("possible elapsed days",elapsed())
    print("first month",[(n,label(days[2]+n-1)[:2]) for n in (19,20,21,22,25)])
    print("bridge",S["offsets"](CONTROL,MONTHS))
