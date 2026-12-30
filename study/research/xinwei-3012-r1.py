"""Inspect a three-chart cluster without equating the title month with a general."""
from datetime import date
from pathlib import Path
import runpy

C=runpy.run_path(str(Path(__file__).with_name("gengyin-charts-3004-r1.py")))
Z,A,D,W=C["Z"],C["A"],C["D"],C["W"]
FIRST=date(1631,5,1).toordinal()
FIFTH=date(1631,5,31).toordinal()
W0=D["winter"](1631)
STEP=D["YEAR"]/24
JIE=(W0+9*STEP,W0+11*STEP)
ZHONG=(W0+8*STEP,W0+10*STEP)
PASS=A["annual"](1631)
# Original titles all say 四月. Digitized chart numbers start at one.
INK={
    165: ("己未","戊辰","子己 巳子 子未 巳子","巳戌卯","子贵 巳虎 戌朱 卯玄"),
    192: ("癸亥","戊午","辰癸 未辰 寅亥 巳寅","辰未戌","辰后 未朱 戌青 寅玄 巳贵"),
    206: ("丙子","丁酉","巳丙 巳巳 子子 子子","巳申寅","子玄 巳勾 申蛇 寅虎"),
}


def sex(n):
    return D["label"](n)[1]


def days(gz,interval):
    a,b=interval
    # Input dates are integer days, inclusive left, exclusive right.
    return tuple(d for d in range(a,b) if sex(d)==gz)


def find(page):
    gz,hour,pairs,trans,marks=INK[page]
    q=days(gz,(FIRST,FIFTH))
    j=days(gz,(int(JIE[0]),int(JIE[1])+1))
    n,=set(q+j)
    lohi,=C["window"](n,hour[1])
    if not JIE[0]<lohi[0]<lohi[1]<JIE[1]:
        raise ValueError("not wholly within the fourth jie-month")
    key,g,t,ink=C["invert"](((4,),gz,hour[1],pairs,trans))
    if not all(x==ink for x in t):
        raise ValueError("unexpected transmission")
    noble,=W["recover"](marks)
    return (n,(4,n-FIRST+1) if q else (5,n-FIFTH+1),key,g,noble)


def matching():
    for page in INK:
        n,m,key,g,noble=find(page)
        h=INK[page][1][1]
        ((lo,hi),)=C["window"](n,h)
        def active(start,end):
            if not start<lo<hi or lo<end<hi:
                raise ValueError("straddles a boundary")
            return "酉" if hi<=end else "申"
        # 朔换 (正月亥), 节换 (正月亥), 平中气, 过宫即时, 次日子正才换.
        trial=("申" if m[0]==4 else "未","申",active(*ZHONG),
               active(PASS["酉"],PASS["申"]),active(int(PASS["酉"])+1,int(PASS["申"])+1))
        yield page,date.fromordinal(n).isoformat(),m,key,g,noble,"".join(trial)


def bound():
    n=find(206)[0]
    row,=[row for row in A["positions"](1631) if row[0]==n]
    _,y,rate=row
    start=y-sum(A["WIDTH"][:A["NAMES"].index("毕")])
    return start,rate,start+17*rate/24,start+19*rate/24


def delays():
    n=find(206)[0]
    for model in A["HYPOTHESES"]:
        u=A["annual"](1631,model)["申"]
        yield model,A["label"](u),17-24*(u-n),19-24*(u-n)


def alternatives():
    gz,hour,pairs,trans,_=INK[206]
    for g in "酉申未":
        key=C["L"]["rotate"](gz,g,hour[1])
        fit="".join(h for h in Z if C["L"]["record"](C["L"]["rotate"](gz,g,h))[0]==pairs)
        yield g,key,C["L"]["record"](key)[0],tuple(t[key] for t in C["TABLES"]),fit


def translation():
    # Bounds for the three cases
    # under a uniform time translation of all events. Units: historical hours.
    for name,(a,b) in (("平中气",ZHONG),("过宫",(PASS["酉"],PASS["申"]))):
        spans=[C["window"](find(p)[0],INK[p][1][1])[0] for p in INK]
        # The first date must already be in 酉. The last must still be in 酉.
        # Supremum from end of first hour, infimum from start of last hour.
        yield name,24*(spans[-1][0]-b),24*(spans[0][1]-a)


if __name__=="__main__":
    for r in matching():
        print(*r)
    for u in (*JIE,*ZHONG,PASS["酉"],PASS["申"]):
        print(*A["label"](u))
    for row in alternatives():
        print(*row)
    print("毕",*[float(x) for x in bound()])
    for m,label,a,b in delays():
        print(m,label,float(a),float(b))
    for m,a,b in translation():
        print(m,"共同平移小时范围",float(a),float(b))
