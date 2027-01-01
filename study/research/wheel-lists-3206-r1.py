"""Bifa 10. Require branch, seat, use and full text separately. Include negative rows."""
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


A='乙丑 癸酉 丁丑 癸未 己丑 癸巳 辛巳 癸丑 癸亥'.split()
B='丁卯 己卯 乙酉 辛卯 丁酉 癸卯 乙卯 己酉 辛酉'.split()


def audit():
    books=L['X']['tables']()
    rows={}
    for k,xy,v in S['plates']():
        j=k[2:]
        if j not in ('6','7'):
            continue
        q=L['Q']['analyze'](k)
        rec=dict(listed=k[:2] in (A if j=='6' else B),old=k[:2] in ((set(A)-{'己丑'})|{'己酉'} if j=='6' else B),
                 q=q,words={n:t[k] for n,t in books.items()})
        if k=='癸酉6':
            rec['readings']={}
            for initial in q['eligible']:
                w=''.join(S['shift'](initial,i*q['delta']) for i in range(3))
                rec['readings'][initial]=dict(w=w,mask=E['flags'](k,w)['mask'],gods=gods(k,w))
        rows[k]=rec
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
