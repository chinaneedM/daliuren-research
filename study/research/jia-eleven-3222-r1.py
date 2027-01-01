"""Six Jia headings, one column. Contrast source, conditional reading and rule."""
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

post=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))['post']


def audit():
    entries={}
    plates=L['X']['tables']()
    for k,xy,v in S['plates']():
        if k[0]!='甲' or k[2:]!='11':
            continue
        q=L['Q']['analyze'](k)
        up=''.join(e[0] for e in q['lessons'])
        words={n:t[k] for n,t in plates.items()}
        trials={}
        for w in dict.fromkeys(words.values()):
            f=E['flags'](k,w)
            trials[w]=dict(mask=f['mask'],seats=f['seats'],gods=gods(k,w),
                           ghost=r(w[-1],k[0])=='克',horse=w[-1]==post(k[1]),
                           back=set(w)<=set(up),distinct=''.join(c for c in Z if c in up+w),
                           follows=f['seats'][1:]==w[:2])
        depth={x:sum(len(m.split('=')[1]) for m in marks if not m.startswith(q['ground'][x]+'='))
               for x,marks in q['marks'].items()}
        entries[k]=dict(q=q,words=words,trials=trials,omitSeat=depth)
    return entries


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
