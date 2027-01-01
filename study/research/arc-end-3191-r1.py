"""Bifa 19. Can a consecutive or regular triple have paired ends?"""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']



def audit():
    books={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,w in t.items():
            if L['X']['D']['kind'](w)!='三支':
                continue
            if (Z.index(w[0])+Z.index(w[2]))%12==1:
                rows[k]=dict(xy=L['tops'](k),w=w,mask=E['flags'](k,w)['mask'],
                    steps=[(Z.index(b)-Z.index(a))%12 for a,b in zip(w,w[1:])])
        books[n]=rows
    return dict(books=books,cases=E['probe'](['丙寅12','戊寅12','壬寅2','甲午12','甲子2']))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
