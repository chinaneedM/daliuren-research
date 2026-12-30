"""Compare documentary forecasts and approximate offsets. No ephemeris or chart code."""
from fractions import Fraction as F
from pathlib import Path
import json

DATA = Path(__file__).resolve().parents[1] / 'data'
D = json.loads((DATA / 'eclipse-offsets-2951-r1.json').read_text(encoding='utf-8'))
Q = json.loads((DATA / 'shunzhi-eclipse-local-time-2940-r1.json').read_text(encoding='utf-8'))
Z = '子丑寅卯辰巳午未申酉戌亥'


def cycle(first, day):
    stem,branch = '甲乙丙丁戊己庚辛壬癸', Z
    if day not in range(1,31):
        raise ValueError(day)
    return stem[(stem.index(first[0])+day-1)%10]+branch[(branch.index(first[1])+day-1)%12]


def units(row, h=4, b=100, c=100, *, omit_zero=False):
    """Only for 卷三. Allow the written 初四刻 as an unreduced sum."""
    z,t,k,f,s = row
    if z not in list(Z) or t not in ('初','正') or not 0<=k<=h or not 0<=s<c:
        raise ValueError(row)
    if f is None:
        if not omit_zero:
            return None
        f=0
    if not 0<=f<b:
        raise ValueError(row)
    return (2*Z.index(z)-(t=='初'))*h + k + F(f,b) + F(s,b*c)


def duration_error(h,b,c):
    k,f,s = D["duration"]
    return (units(D["end"],h,b,c)-units(D["start"],h,b,c)
            -k-F(f,b)-F(s,b*c))


def reference(group):
    sign,k,f = D['approx'][group]
    return {'加':1,'减':-1}[sign]*(15*k+f)


def differences(c=100, *, omit_zero=False, half_override=None):
    tab=D["maximum"]
    base=units(tab["京师"],c=c)
    result={}
    for group in D["approx"]:
        row=tab[group].copy()
        if group in (half_override or {}):
            row[1]=half_override[group]
        t=units(row,c=c,omit_zero=omit_zero)
        if t is not None:
            result[group]=900*(t-base)-60*reference(group)
    return result


def align_qing(*, provisional=False):
    # Compare each named location. Preserve grouped rows, do not count them
    # as independent events. Only the provisional pass admits 门川 -> 四川.
    ref={p:reference(g) for g in D["approx"] for p in g.split("、")}
    pairs={}
    for row in Q["records"]:
        if not provisional and row["status"]!="READABLE":
            continue
        for name in row["place"].split("、"):
            label='四川' if provisional and name=='门川' else name
            if label in ref:
                pairs[name]=(row["offset_from_beijing"],ref[label])
    return pairs


if __name__ == '__main__':
    for month,first,days in [(11,'乙酉',[15,25,26]),(12,'乙卯',[4,20,21,22])]:
        print(month,[(day,cycle(first,day)) for day in days])
    print('食限差（刻）',[(c,duration_error(4,100,c)) for c in (94,100,120)])
    print('崇祯原栏对约数，差为等长时秒')
    for g,v in differences(omit_zero=True).items():
        print(g, reference(g),float(v))
    print('四川只换初正', float(differences(half_override={'四川':'初'})['四川']))
    for provisional in (False,True):
        pairs=align_qing(provisional=provisional)
        print('顺治逐地名，含暂读',provisional,pairs)
        print('同值',sum(x==y for x,y in pairs.values()),'反号同量',sum(x==-y for x,y in pairs.values()))
