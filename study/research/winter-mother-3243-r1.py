"""Chart reconstruction: winter is an extra condition, not a way to select the rotation."""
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



def audit():
    out={}
    for k,b,u,xy,t in entries():
        if k[:2]!='甲寅':
            continue
        q=L['Q']['analyze'](k)
        out[k]=dict(lessons=q['lessons'],up=u,eligible=q['eligible'],words=t,
                    first=''.join(n for n,w in t.items() if w.startswith('子')),
                    stem=xy[0]=='子',role=''.join(str(j+1) for j,x in enumerate(u) if x=='子'),
                    void=E['flags'](k,'子亥戌')['mask'][0])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
