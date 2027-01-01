"""Bifa 55. Solve the direct and interchanged net equations on Z/12."""
from pathlib import Path
import runpy
import json

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
L=A['L']
Z=S['Z']


def audit():
    books=L['X']['tables']()
    rows={}
    for k,xy,v in S['plates']():
        a,b=L['Q']['HOMES'][k[0]],k[1]
        targets=S['shift'](a,1)+S['shift'](b,1)
        direct=xy==targets
        swap=xy==targets[::-1]
        if not (direct or swap):
            continue
        breakers=''.join(S['shift'](x,6+int(k[2:])-1) for x in xy)
        for z,x in zip(breakers,xy):
            if S['shift'](z,1-int(k[2:]))!=S['shift'](x,6):
                raise ValueError(k)
        rows[k]=dict(bases=a+b,xy=xy,direct=direct,swap=swap,
                     void=v,mask=''.join(str(int(c in v)) for c in xy),opposed_by=breakers,
                     words={n:t[k] for n,t in books.items()})
    rates={}
    for n in books:
        direct={k:r['words'][n] for k,r in rows.items() if r['direct']}
        readable={k:t for k,t in direct.items() if L['X']['D']['kind'](t)=='三支'}
        excluded={k:t for k,t in readable.items() if t!=t[0]+S['shift'](t[0],1)+S['shift'](t[0],2)}
        rates[n]=dict(readable=len(readable),advance=len(readable)-len(excluded),excluded=excluded)
    return dict(rows=rows,rates=rates)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
