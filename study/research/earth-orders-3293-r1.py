"""Separate order on the four earth signs from board displacement and seats."""
from collections import Counter
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


D=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
EARTH=set('丑辰未戌')


def earth(w):
    return known(w) and set(w)<=EARTH


def order(w):
    for step in (3,-3):
        if w[1:]==move(w[0],step)+move(w[0],2*step):
            return step
    return 0


def audit():
    tables={}
    for n,t in L['X']['tables']().items():
        rows={}
        hist=Counter()
        for k,w in t.items():
            if not earth(w):
                continue
            d=(1-int(k[2:]))%12
            step=order(w)
            loc=''.join(move(v,-d) for v in w)
            row=dict(w=w,step=step,board=d,seats=loc,repeat=len(set(w))<3)
            for mark,above,below in [('po','丑','辰'),('shuai','戌','未')]:
                at=[i+1 for i,pair in enumerate(zip(w,loc)) if pair==(above,below)]
                row[mark]=at
                if move(below,d)==above:
                    hist[mark+'Board']+=1
                if at:
                    hist[mark+'In']+=1
                if 1 in at:
                    hist[mark+'First']+=1
            rows[k]=row
            hist[str(step)]+=1
            if step and step%12==d:
                hist['aligned']+=1
            if d==6:
                hist['reversal']+=1
        tables[n]=dict(rows=rows,hist=dict(hist))
    return tables


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
