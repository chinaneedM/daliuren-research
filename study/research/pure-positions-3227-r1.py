"""Check six slots and six unique signs separately. Try relaxing the first choice."""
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


G=runpy.run_path(str(Path(__file__).with_name('interval-reach-3224-r1.py')))
WORDS={'3':['酉未巳','未巳卯'],'11':['丑卯巳','卯巳未']}


def audit():
    books={}
    for n,t in L['X']['tables']().items():
        out={}
        for k,w in t.items():
            if w not in WORDS.get(k[2:],[]):
                continue
            up=''.join(i[0] for i in L['Q']['analyze'](k)['lessons'])
            f=up+w[1:]
            out[k]=dict(up=up,w=w,initialIn=w[0] in up,slots=f,allYin=set(f)<=set(Z[1::2]),
                        unique=len(set(f)),missing=''.join(x for x in Z[1::2] if x not in up+w))
        books[n]=out
    relaxed=[]
    for j,t in G['audit']().items():
        for k,v in t['rows'].items():
            for w in WORDS[j]:
                if set(w+v['up'])!=set(Z[1::2]):
                    continue
                relaxed.append(dict(key=k,up=v['up'],test=w,inLessons=w[0] in v['up'],
                                    pool=v['pool'],depths=v['depths'],chosen=v['w']))
    return dict(books=books,relaxed=relaxed)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
