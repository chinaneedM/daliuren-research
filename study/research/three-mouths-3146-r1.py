"""Check the three Kejing conditions against each legible chart, isolate uncertain slots."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def check(profile):
    books=L['X']['tables']()
    out={n:{m:dict(yes=[],unknown=[]) for m in ['K1','K2','K3','K1X','C1']} for n in books}
    special={}
    for k,xy,v in S['plates']():
        h=S['shift'](k[1],-S['ST'].index(k[0]))
        t=S['shift'](h,-3)
        m=1-int(k[2:])
        upper=S['shift'](h,m)
        for i,q in enumerate('昼夜'):
            x=E['T']['mount'](k,i,profile,'玄')[0]
            predicates=dict(K1=upper==t,K2=x==h,K3=x==upper,K1X=upper==t==x,
                            C1=S['shift'](t,m)==h==x)
            tag=k+q
            if predicates['K1X'] or predicates['C1']:
                special[tag]=dict(head=h,tail=t,warrior=x,words={n:b[k] for n,b in books.items()})
            for n,b in books.items():
                w=b[k]
                for label,ok in predicates.items():
                    if not ok:
                        continue
                    target=t if label in ['K1','K1X'] else x
                    if L['X']['D']['kind'](w)!='三支':
                        out[n][label]['unknown'].append(tag)
                    elif w[0]==target:
                        out[n][label]['yes'].append(tag)
    return dict(books=out,special=special)


def audit():
    return {p:check(p) for p in L['PROFILES']}


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
