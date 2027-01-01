"""Bifa 19. Test reciprocal placement and generation without identifying a stem with its lodge."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    rows={}
    r=S['relations']
    for k,xy,v in S['plates']():
        g,b=k[:2]
        h=S['shift'](xy[0],int(k[2:])-1)
        x,y=xy
        if x!=b and y!=h:
            continue
        rows[k]=dict(xy=xy,base=h+b,top=x==b,returning=y==h,
                pair=r(g,b),local=[r(g,x),r(b,y)],
                own=[r(h,x),r(b,y)],cross=[r(g,y),r(b,x)],
                relation=r(x,y),void=E['flags'](k,xy)['mask'])
    cited={}
    for k,xy,v in S['plates']():
        if k not in {'壬午9','辛卯6','壬辰8','丙午11'}:
            continue
        h=S['shift'](xy[0],int(k[2:])-1)
        pairs=xy+h+k[1]+xy[0]+k[1]+h+xy[1]
        cited[k]=dict(xy=xy,base=h+k[1],roles=rows.get(k),
            edges=[pairs[i:i+2] for i in range(0,len(pairs),2)
                   if sum(Z.index(z) for z in pairs[i:i+2])%12==1])
    return dict(rows=rows,cited=cited)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
