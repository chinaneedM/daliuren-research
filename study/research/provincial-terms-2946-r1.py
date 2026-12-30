"""Recheck printed units and differences. No assumptions about civil date rollover."""
from fractions import Fraction
from pathlib import Path
import json

DATA = Path(__file__).resolve().parents[1] / 'data'
D = json.loads((DATA / 'provincial-terms-2946-r1.json').read_text(encoding='utf-8'))
Z = '子丑寅卯辰巳午未申酉戌亥'


def clock(row, *, blank_zero=False):
    b,h,k,f = row
    if b not in list(Z) or h not in ('初','正') or type(k)!=int or not 0<=k<4:
        raise ValueError(row)
    if f is None:
        if not blank_zero:
            return None
        f=0
    if type(f)!=int or not 0<=f<15:
        raise ValueError(row)
    # Signed coordinate from 子正. 子初 deliberately remains negative.
    return (2*Z.index(b) - (h=='初'))*60 + 15*k + f


def minutes(book, term, *, blank_zero=False):
    rows = D[book]
    return {p:clock(v,blank_zero=blank_zero)
            for p,v in zip(rows['columns'],rows[term],strict=True)}


def deltas(book, term, anchor, **options):
    table = minutes(book,term,**options)
    base = table[anchor]
    if base is None:
        raise ValueError('missing reference')
    return {p:x-base for p,x in table.items() if x is not None}


def converted(row):
    direction,d,m,s,mm,ss=row
    sign={'东':1,'西':-1}[direction]
    if any(type(x)!=int or x<0 for x in row[1:]) or max(m,s,ss)>=60:
        raise ValueError(row)
    # One arcsecond gives 1/15 second of time. Round only for the printed-seconds test.
    return sign*Fraction(3600*d+60*m+s,15), sign*(60*mm+ss)


def residuals(term):
    # Remove the capital by differencing. Only use literal common place labels.
    theoretical={p:converted(row)[0] for p,row in D['wyg_790_626'].items()}
    delta=deltas('qianlong', term, '浙江')
    return {p:60*x-(theoretical[p]-theoretical['浙江'])
            for p,x in delta.items() if p in theoretical and p!='浙江'}


if __name__=='__main__':
    for book, terms, ref in [('kangxi', ('冬至','大寒'), '顺天府'),
                             ('qianlong', ('立春','雨水'), '浙江')]:
        for term in terms:
            print(book,term,minutes(book,term),'相对'+ref,deltas(book,term,ref))
    for p,row in D['wyg_790_626'].items():
        exact,printed=converted(row)
        print(p, exact,printed,'秒',round(exact)==printed)
    for term in ('立春','雨水'):
        print(term,'以浙江为零点的差值残差（秒）',residuals(term))
