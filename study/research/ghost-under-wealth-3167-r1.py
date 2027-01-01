"""Bifa 27. Test decan hidden stems, and separate wealth on both uppers from identities."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

M=runpy.run_path(str(Path(__file__).with_name('triple-progression-3142-r1.py')))
r=S['relations']


def audit():
    hidden={}
    borrow={}
    branch={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        stem=M['decan'](k,x)
        if r(g,x)=='克' and stem!='-' and r(stem,g)=='克':
            hidden[k]=dict(xy=xy,stem=stem,mask=E['flags'](k,x)['mask'])
        z=M['decan'](k,y)
        if r(g,y)=='克' and z!='-' and r(z,g)=='克':
            branch[k]=dict(xy=xy,stem=z,mask=E['flags'](k,y)['mask'])
        if r(g,x)==r(g,y)=='克':
            borrow[k]=dict(xy=xy,base=r(g,b),same=x==y,mask=E['flags'](k,xy)['mask'])
    return dict(hidden=hidden,branch=branch,borrow=borrow)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
