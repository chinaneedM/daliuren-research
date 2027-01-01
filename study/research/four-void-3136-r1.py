"""Bifa 74. Score void by position, with a separate sky-general exception."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    ts=L['X']['tables']()
    lessons={}
    seen={n:0 for n in ts}
    data={n:{} for n in ts}
    for k,xy,v in S['plates']():
        word=''.join(q[0] for q in L['Q']['analyze'](k)['lessons'])
        top=E['flags'](k,word)
        if '0' not in top['mask']:
            lessons[k]=top
        for n,r in ts.items():
            w=r[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            seen[n]+=1
            a=E['flags'](k,w)
            m=a['mask']
            trine=any(set(w)==set(group) for group in ['申子辰','亥卯未','寅午戌','巳酉丑'])
            if '0' not in m or trine and m.count('0')==1:
                gods=E['T']['D']['A']['gods'](k,w)
                a.update(trine=trine,gods=gods,
                         exception=['昼夜'[i] for i,j in enumerate(gods) if '0' in m and j[m.index('0')]=='空'])
                data[n][k]=a
    compare={}
    for k in set().union(*(r.keys() for r in data.values())):
        if any(k in r and '0' not in r[k]['mask'] for r in data.values()):
            compare[k]={n:t[k] for n,t in ts.items()}
    return dict(lessons=lessons,seen=seen,data=data,compare=dict(sorted(compare.items())))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
