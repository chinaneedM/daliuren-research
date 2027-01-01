"""Bifa 14. Test the named animal set against the element of each general."""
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


def audit():
    books=L['X']['tables']()
    out={n:{} for n in books}
    empty={}
    for k,xy,v in S['plates']():
        g=k[0]
        mask=E['flags'](k,xy)['mask']
        if all(r(g,z)=='克' for z in xy) and '0' not in mask:
            empty[k]=dict(xy=xy,mask=mask)
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            a=gods(k,w)
            hit=[set(u)==set('青蛇玄') for u in a]
            water=set(w)==set('申子辰')
            if not (water or any(hit)):
                continue
            out[n][k]=dict(w=w,xy=xy,water=water,hit=hit,gods=a,element=[''.join(S['E'][HOME[c]] for c in u) for u in a],
                           group=r(g,'子'),mask=E['flags'](k,w)['mask'],firstSeat=S['shift'](w[0],int(k[2:])-1))
    return dict(empty=empty,books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
