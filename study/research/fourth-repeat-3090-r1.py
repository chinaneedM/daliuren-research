"""Bifa 93. Test the first and fourth lessons in the full rotation domain."""
from pathlib import Path
import runpy
import json

W=runpy.run_path(str(Path(__file__).with_name('five-war-3079-r1.py')))
L=W['L']
S=W['S']
Q=L['Q']
HEAD='辛酉12 乙酉6 乙巳2 戊寅10'.split()


def trial(k,lessons):
    hits=[]
    for i,(a,b) in enumerate(lessons,1):
        relation=S['relations'](b,a)
        if relation in ('克','受克'):
            hits.append((i,a,relation))
    layer=[r for r in hits if r[2]=='克'] or hits
    positions=''.join(str(i) for i,x,v in layer)
    raw=''.join(dict.fromkeys(x for i,x,v in layer))
    parity=''.join(x for x in raw if S['Z'].index(x)%2==S['ST'].index(k[0])%2)
    return dict(positions=positions,pool=parity or raw)


def audit():
    out={}
    tables=L['X']['tables']()
    for k,xy,void in S['plates']():
        r=Q['analyze'](k)
        lessons=r['lessons']
        x=lessons[0][0]
        if (x==lessons[3][0])!=(xy[1]==Q['HOMES'][k[0]]):
            raise ValueError(k)
        if x!=lessons[3][0]:
            continue
        case=trial(k,lessons)
        if set(case['pool'])!=set(r['eligible']) or case['positions']!=r['positions']:
            raise ValueError(k)
        pos=case['positions']
        witness='4' in pos and '1' not in pos
        out[k]=dict(lessons=lessons,**case,remove_fourth=trial(k,lessons[:3]),witness=witness,
                    forced=witness and case['pool']==x,books={n:t[k] for n,t in tables.items()})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
