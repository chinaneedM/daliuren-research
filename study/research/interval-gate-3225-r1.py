"""The same endpoints can fit two incompatible senses of 前 in reverse intervals."""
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
    out={}
    for k,w in L['X']['tables']()['S'].items():
        if k[2:] not in ('3','11'):
            continue
        d=1-int(k[2:])
        if w[1:]!=S['shift'](w[0],d)+S['shift'](w[1],d):
            continue
        flags=E['flags'](k,w)
        seats=flags['seats']
        row=dict(w=w,seats=seats,mask=flags['mask'])
        for label,p in [('干',L['Q']['HOMES'][k[0]]),('支',k[1])]:
            def hits(word,offset):
                return ''.join(str(i+1) for i,x in enumerate(word) if x==S['shift'](p,offset))
            row[label]=dict(p=p,skyMinus=hits(w,-1),seatPlus=hits(seats,1),
                            skyPlus=hits(w,1),seatMinus=hits(seats,-1))
        out[k]=row
    examples={}
    for k in ['辛巳3','辛卯3']:
        q=L['Q']['analyze'](k)
        examples[k]=dict(q=q,tables={n:t[k] for n,t in L['X']['tables']().items()})
    return dict(rows=out,examples=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
