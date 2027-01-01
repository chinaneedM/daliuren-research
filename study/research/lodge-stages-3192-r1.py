"""Bifa 19. Stages are relative to a subject. Keep a three-branch locus separate."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']


def tai(a,earth='子'):
    return next(x for x in Z if S['stage'](a,x,{'子':'寅','午':'申'}[earth])=='胎')



def audit():
    seats={}
    for e in '子午':
        rows={}
        for k,xy,v in S['plates']():
            if k[2:]!='1' or k[0] in rows:
                continue
            g=k[0]
            z=tai(g,e)
            h=xy[0]
            rows[g]={}
            for q in Z:
                stage=S['stage'](z,q)
                if stage in ('生','绝') or q==h:
                    rows[g][q]=dict(z=z,home=h,stage=stage,stem=S['stage'](g,q),
                            attacks=r(q,z)=='克',direct=r(g,z)=='克',
                            opposite=S['shift'](q,6)==z)
        seats[e]=rows
    books={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,w in t.items():
            if L['X']['D']['kind'](w)!='三支' or not set(w)<=set('寅申巳亥') :
                continue
            loc=E['flags'](k,w)['seats']
            rows[k]=dict(w=w,seats=loc,distinct=len(set(w)),stages=''.join(S['stage'](a,b) for a,b in zip(w,loc)))
        books[n]=rows
    return dict(seats=seats,books=books)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
