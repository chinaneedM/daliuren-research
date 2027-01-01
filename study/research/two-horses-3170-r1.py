"""Bifa 26. Ding-ridden wealth and wealth as day post horse are different tests."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

M=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
r=S['relations']
ding,post=M['ding'],M['post']
gods=E['T']['D']['A']['gods']


def audit():
    out={}
    for k,xy,v in S['plates']():
        if k[2:]!='1':
            continue
        g,b=k[:2]
        d,h=ding(k),post(b)
        z=[u for u in Z if r(g,u)=='克']
        out[k[:2]]=dict(ding=d,horse=h,wealth=''.join(z),D=d in z,H=h in z,
                        same=d==h,months=[m for m in range(1,13) if M['horse'](m)==d])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
