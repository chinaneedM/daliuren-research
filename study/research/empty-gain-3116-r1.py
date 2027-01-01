"""Bifa 57. Track position, phase and both kinds of void for each cited key."""
from pathlib import Path
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
L=A['L']
T=A['T']
R=A['R']
CASES='丙午4 壬午4 癸未6 戊子12 癸未5 乙巳2 甲戌12 甲寅12'.split()


def flags(k,word):
    # Preserve a void seat even if the upper branch itself is void (1 + 2 = 3).
    raw=R['voids'](k,word)
    v=raw['void']
    raw['mask']=''.join(str(int(a in v)+2*int(b in v)) for a,b in zip(word,raw['seats']))
    return raw


def row(k,xy,word):
    raw=flags(k,word)
    raw.update(xy=xy,relation=[S['relations'](x,k[0]) for x in word],
               generals=T['D']['A']['gods'](k,word),
               seated=[S['relations'](a,b) for a,b in zip(raw['seats'],word)],
               seats_stage=[S['stage'](x,y) for x,y in zip(word,raw['seats'])],
               self_stage=[S['stage'](k[0],x) for x in word])
    return raw


def probe(named):
    out={}
    t=L['X']['tables']()
    for k,xy,v in S['plates']():
        if k not in named:
            continue
        lessons=L['Q']['analyze'](k)['lessons']
        out[k]=dict(lessons=lessons,tops=row(k,xy,''.join(r[0] for r in lessons)),words={})
        for n,book in t.items():
            s=book[k]
            out[k]['words'][n]=row(k,xy,s) if L['X']['D']['kind'](s)=='三支' else dict(unknown=s)
    return out


def audit():
    candidates=[]
    for k,xy,v in S['plates']():
        if k[0]=='戊' and xy[0]=='午' and '午' in v:
            candidates.append(k)
    return dict(candidates=candidates,cases=probe(CASES))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
