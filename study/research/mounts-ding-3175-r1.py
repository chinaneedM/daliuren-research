"""Bifa 25. Horse and tiger positions, and the targets of a Ding branch."""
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

M2=runpy.run_path(str(Path(__file__).with_name('triple-progression-3142-r1.py')))


def observe(k,xy,a,books):
    out={}
    for n,t in books.items():
        w=t[k]
        s=w if L['X']['D']['kind'](w)=='三支' else ''
        out[n]=dict(w=w,p=M['positions'](xy+s,a))
    return dict(top=a,seat=S['shift'](a,int(k[2:])-1),xy=xy,mask=E['flags'](k,a)['mask'],
                gods=gods(k,a),words=out)

HORSE='甲寅11 甲寅1 甲寅3 甲寅4 戊午6 戊子6 戊辰6 戊辰8 戊辰10'.split()
MONTH='乙巳10 庚辰8 辛巳10'.split()


def audit():
    horses={}
    targets={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        if k in HORSE:
            z='申' if g=='甲' else '寅'
            horses[k]=observe(k,xy,z,books)
            horses[k].update(post=post(b),control=r(z,g)=='克')
        a=ding(k)
        for j,u in enumerate(gods(k,a)):
            if u not in '蛇白':
                continue
            if a in xy and (r(a,g)=='克' or r(a,b)=='克'):
                item=observe(k,xy,a,books)
                item.update(stem=r(a,g)=='克',house=r(a,b)=='克',general=u)
                targets[k+'昼夜'[j]]=item
    months={}
    for i,z in enumerate('戌酉申未午巳辰卯寅丑子亥'):
        eye='辰未戌丑'[i//3]
        if eye!=z:
            continue
        rows={}
        for k,xy,v in S['plates']():
            if ding(k)!=z or S['stage'](k[0],z)!='墓' or z not in xy:
                continue
            rows[k]=dict(xy=xy,gods=gods(k,z),seat=E['flags'](k,z)['seats'])
        months[str(i+1)]=rows
    return dict(horses=horses,targets=targets,month=months,samples=E['probe'](
        MONTH+['己巳3','己巳5','乙亥11','辛亥5','乙未8']))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
