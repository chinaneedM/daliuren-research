"""Bifa 73. Backtrack seats and test return-to-home attacks with both lower referents."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

CASES='壬寅12 癸巳2 乙巳2 甲寅12 壬申12 癸卯12'.split()


def audit():
    probe=E['probe'](CASES)
    for k,r in probe.items():
        for v in r['words'].values():
            if 'word' not in v:
                continue
            a=v['seats'][0]
            b=S['shift'](a,int(k[2:])-1)
            v['back']=a+b+S['shift'](b,int(k[2:])-1)
            v['effects']=[S['relations'](u,k[0]) for u in v['back']]
    t=L['X']['tables']()
    returning={}
    full={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        d=int(k[2:])-1
        def hit(a,b):
            return S['relations'](a,b)=='克'
        below=''.join(S['shift'](u,d) for u in '寅辰巳未巳未申戌亥丑'[S['ST'].index(g)]+b)
        if all(hit(u,a) and hit(c,a) for a,u,c in zip(g+b,xy,below)):
            full[k]=dict(xy=xy,below=below)
        z=L['Q']['analyze'](k)
        for n,r in t.items():
            w=r[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            p=w[0]
            home=S['shift'](p,-d)
            seat=S['shift'](p,d)
            pos=''.join(str(i+1) for i,q in enumerate(z['lessons']) if q[0]==p and hit(q[1],p))
            if hit(home,p) and (pos or hit(seat,p)):
                row=returning.setdefault(k,dict(lessons=z['lessons'],books={}))
                row['books'][n]=dict(word=w,pos=pos,seat=seat,seat_attack=hit(seat,p),home=home,
                                      gods=E['T']['D']['A']['gods'](k,p+home))
    controls=E['probe']('癸巳8 癸卯8 癸丑8 癸亥8 癸酉8 癸未8 丙辰7 丙戌7'.split())
    return dict(probe=probe,returning=returning,full=full,controls=controls)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
