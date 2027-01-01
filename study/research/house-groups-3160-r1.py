"""Bifa 29–30. Keep the group, its source, and all individual elements distinct."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

GROUPS={'合':dict(zip(('申子辰','亥卯未','寅午戌','巳酉丑'),'水木火金')),
        '方':dict(zip(('亥子丑','寅卯辰','巳午未','申酉戌'),'水木火金'))}
D=E['T']['D']
def label(w):
    if len({D['G'][x] for x in w})==1:
        return '同',D['G'][w[0]]
    for typ,groups in GROUPS.items():
        for u,elem in groups.items():
            if set(w)==set(u):
                return typ,elem
    return '-',None


def audit():
    books=L['X']['tables']()
    hosts={'甲申9','乙酉9','乙酉12','丁未5','丁未9','癸卯9','甲午2','丙戌2',
           '甲辰5','甲戌9','壬午9','癸酉10','己巳5','丙寅2','癸酉1'}
    out={n:{} for n in books}
    prefix={n:{} for n in books}
    cited={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        if k in hosts:
            cited[k]=dict(xy=xy,words={n:t[k] for n,t in books.items()})
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            typ,elem=label(w)
            if D['G'][w[0]]==D['G'][w[1]] and D['G'][w[1]]!=D['G'][w[2]]:
                first=(S['relations'](w[0],g),S['relations'](w[0],b))
                test={('生','受生'):'29',('生','克'):'弃',('受生','生'):'30',('克','生'):'卖'}.get(first)
                if test:
                    prefix[n][k]=dict(w=w,typ=typ,test=test)
            if elem is None:
                continue
            z='寅巳辰申亥'['木火土金水'.index(elem)]
            u,r=S['relations'](z,g),S['relations'](z,b)
            hit={('生','受生'):'29',('生','克'):'弃',('受生','生'):'30',('克','生'):'卖'}.get((u,r))
            if hit:
                out[n][k]=dict(w=w,source=typ,group=elem,name=hit,mask=E['flags'](k,w)['mask'])
    return dict(books=out,cited=cited,prefix=prefix,path=L['Q']['analyze']('甲辰5'))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
