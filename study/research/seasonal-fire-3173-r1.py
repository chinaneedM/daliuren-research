"""Bifa 25. Seasonal huogui moves by a quarter. Ghost tests are separate."""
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

LIST=set(('甲申夜 戊申夜 庚申夜 甲寅夜 庚寅夜 戊寅夜 乙卯夜 己卯夜 丁卯昼 '
          '甲午昼 庚午昼 戊午昼 丁巳昼 辛巳夜 甲辰昼 戊辰昼 庚辰昼 癸未昼 辛丑夜 壬辰昼').split())


def audit():
    out={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        y=xy[1]
        if y not in '午酉子卯' or r(y,b)!='克':
            continue
        season='春夏秋冬'['午酉子卯'.index(y)]
        for j,u in enumerate(gods(k,y)):
            if u not in '蛇朱':
                continue
            time='昼夜'[j]
            item=dict(xy=xy,season=season,general=u,listed=k[:2]+time in LIST,
                      hidden=ding(k),counter=r('丁',g)=='克',words={})
            for n,t in books.items():
                w=t[k]
                item['words'][n]=dict(w=w,last=(w[-1]==ding(k)
                    if L['X']['D']['kind'](w)=='三支' else None))
            out[k+time]=item
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
