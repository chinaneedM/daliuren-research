"""Compare the center, the actual middle, and any transmission against both tops."""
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


TRINES='申子辰 寅午戌 亥卯未 巳酉丑'.split()
PUNISH=dict(zip(Z,'卯戌巳子辰申午丑寅酉未亥'))
BREAK=dict(zip(Z,'酉辰亥午丑申卯戌巳子未寅'))


def pair(a,b):
    i,j=Z.index(a),Z.index(b)
    return ''.join(x for x,f in [('合',(i+j)%12==1),('刑',PUNISH[a]==b or PUNISH[b]==a),
                                   ('冲',(i-j)%12==6),('破',BREAK[a]==b),('害',(i+j)%12==7)] if f)


def scope(w,xy):
    t=next((t for t in TRINES if set(w)==set(t)),None)
    if not t:
        return
    edges={l+r:pair(a,b) for l,a in zip('干支',xy) for r,b in zip('初中末',w)}
    out={}
    for mode,slots in [('仲',[w.index(t[1])]),('中',[1]),('任',range(3))]:
        tag=''.join(v for k,v in edges.items() if '初中末'.index(k[1]) in slots)
        out[mode]=dict(he='合' in tag,old=any(a in tag for a in '刑冲害'),
                       wide=any(a in tag for a in '刑冲破害'),po='破' in tag)
    return dict(w=w,tops=xy,center=t[1],edges=edges,scope=out)


def audit():
    counts={}
    samples={}
    for k,b,u,xy,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            v=scope(w,xy)
            if not v:
                continue
            for mode,q in v['scope'].items():
                c=counts.setdefault(n,{}).setdefault(mode,Counter())
                c['all']+=1
                for tag in ('he','old','wide','po'):
                    c[tag]+=int(q[tag])
                c['both']+=int(q['he'] and q['wide'])
                c['oldBoth']+=int(q['he'] and q['old'])
            row=samples.setdefault(k,{})
            x=row.setdefault(w,dict(tops=xy,center=v['center'],edges=v['edges'],tables=''))
            x['tables']+=n
    return dict(counts=counts,samples=samples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
