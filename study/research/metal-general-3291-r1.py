"""Which branch carries Gou or Kong? Keep the initial and the plate separate."""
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
    result={}
    profiles={}
    for k,b,u,x,t in entries():
        if k[0]=='癸' and u[0]=='巳':
            profiles[k]=dict(up=u,tables=t,positions={p:gods(k,'巳酉丑',p) for p in 'ABC'})
        for n,w in t.items():
            if not known(w):
                continue
            r=result.setdefault(n,dict(metal=[],iniChou=[],fireChou=[],atChou=[],atWu=[]))
            if set(w)!=set('巳酉丑'):
                if k[0] in '丙丁' and w[0]=='丑':
                    r['fireChou'].append([k,w])
                continue
            r['metal'].append(k)
            if w[0]=='丑':
                r['iniChou'].append(k)
            if k[0] not in '丙丁':
                continue
            names=gods(k,'丑'+w)
            r['atChou'].append([k,w,names])
            for i,row in enumerate(names):
                if row[1] in '贵常勾':
                    r['atWu'].append([k,i,row[1]])
    return dict(tables=result,profiles=profiles)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
