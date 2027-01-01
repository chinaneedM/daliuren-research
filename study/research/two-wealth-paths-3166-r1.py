"""Bifa 27 and 28. Reuse neutral group classification, testing both uppers independently."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

M=runpy.run_path(str(Path(__file__).with_name('house-groups-3160-r1.py')))
r=S['relations']


def audit():
    books=L['X']['tables']()
    out={n:{} for n in books}
    ends={n:{} for n in books}
    for k,xy,v in S['plates']():
        g=k[0]
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            if r(g,w[0])==r(g,w[-1])=='生' and r(g,xy[0])=='克' and r(w[0],xy[0])=='生':
                ends[n][k]=dict(xy=xy,w=w,mid=r(g,w[1]))
            src,phase=M['label'](w)
            if not phase:
                continue
            u='寅巳辰申亥'['木火土金水'.index(phase)]
            tags=[]
            for site,z in zip('干支',xy):
                if r(u,z)!='生':
                    continue
                if r(g,u)=='克' and r(z,g)=='克':
                    tags.append('财鬼'+site)
                if r(g,u)=='生' and r(g,z)=='克':
                    tags.append('还债'+site)
            if tags:
                out[n][k]=dict(w=w,xy=xy,src=src,tags=tags,phase=phase,
                               mask=E['flags'](k,w)['mask'],uppers=E['flags'](k,xy)['mask'])
    cases=E['probe'](['甲'+b+'5' for b in '子寅辰午申戌']+
                     ['壬寅7','壬寅9','壬戌5','甲午9','丁丑9','丁丑11','丙子9',
                      '己丑9','己巳9','丁亥12','乙巳10','乙亥4'])
    return dict(books=out,ends=ends,cases=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
