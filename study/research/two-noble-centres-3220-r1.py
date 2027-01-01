"""Join the earlier all-noble and bracketing claims without using either result."""
from pathlib import Path
import json

Z='子丑寅卯辰巳午未申酉戌亥'


def between(u,v):
    return ''.join(z for i,z in enumerate(Z) if {Z[i-1],Z[(i+1)%12]}=={u,v})


def audit():
    records=json.loads((Path(__file__).resolve().parents[1]/'data/six-independent-3218-r1.json').read_text(encoding='utf8'))
    a={}
    classes={}
    for k,(up,sky,mask,day,night,*_) in records['rows'].items():
        x,y=up[0],up[2]
        h,b=Z[sky.index(x)],Z[sky.index(y)]
        pair=Z[day.index('贵')]+Z[night.index('贵')]
        low=between(h,b)
        high=between(x,y)
        if set(x+y)<=set(pair):
            name='重位' if x==y else ('夹一' if high else ('相冲' if abs(Z.index(x)-Z.index(y))==6 else '隔四步'))
            a[k]=dict(xy=x+y,hb=h+b,pair=pair,low=low,high=high,kind=name)
        if low:
            classes.setdefault(k[:2],dict(hb=h+b,low=low,centres=[]))['centres'].append(high)
    return dict(nobles=a,days=classes)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
