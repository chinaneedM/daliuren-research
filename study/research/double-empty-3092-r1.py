"""Bifa 94. Narrow the eight double void ghosts to actually visible roles."""
import runpy
import json
from pathlib import Path
from collections import Counter

A=runpy.run_path(str(Path(__file__).with_name('source-receiver-3091-r1.py')))
L=A['L']
S=A['S']
R=A['R']
W=A['W']
FIN='戊辰9 壬午5 壬寅12 庚子12 丙午12 己酉12'.split()


def mask(k,s):
    c=R['voids'](k,s)
    return ''.join(str(int(x in c['void'])+2*int(y in c['void'])) for x,y in zip(s,c['seats']))


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        double={}
        counts=Counter()
        finance={}
        for k,xy,v in S['plates']():
            s=t[k]
            read=L['X']['D']['kind'](s)=='三支'
            if k in FIN or k=='乙酉9':
                finance[k]=dict(s=s,xy=xy)
                if read:
                    c=R['voids'](k,s)
                    finance[k].update(seats=c['seats'],mask=mask(k,s),
                        wealth=''.join(str(int(S['relations'](k[0],x)=='克')) for x in s),
                        leaking=''.join(str(int(S['feeds'](x,u))) for x,u in zip(s,c['seats'])),
                        generals={p:W['D']['A']['gods'](k,s,p) for p in L['PROFILES']})
            if k[0] not in '甲乙':
                continue
            for b in '申酉':
                status=mask(k,b)
                four=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
                pos=R['P']['positions'](xy+(s if read else ''),b)
                if status=='3':
                    double[k+b]=dict(four=four,word=s,positions=pos,read=read)
                if read:
                    counts[status+('见' if pos else '无')]+=1
                else:
                    counts['缺']+=1
        out[n]=dict(double=double,counts=dict(counts),finance=finance)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
