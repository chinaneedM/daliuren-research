"""Two explicit parent readings versus four places where the sign may be seen."""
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
    labels={'子':dict(sign='父',inside='癸',stem='母'),'亥':dict(sign='母',inside='壬',stem='父')}
    out={}
    for k,b,u,xy,t in entries():
        if k[0] not in '甲乙':
            continue
        for n,w in t.items():
            if not known(w):
                continue
            v=out.setdefault(n,dict(first={},up={},allpass={},both={},either={}))
            for label,field in [('first',w[0]),('up',u),('allpass',w),('both',u+w)]:
                s=''.join(x for x in labels if x in field)
                v[label].setdefault(s or '无',[]).append(k)
            v['either'][k]=''.join(x if x in labels else '-' for x in u+w)
    return dict(labels=labels,books=out,
                seats={g:L['Q']['HOMES'][g] for g in '壬癸'})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
