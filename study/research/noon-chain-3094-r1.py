"""Bifa 95. Candidate noon, actual noon and a parent at its tomb under Tiger."""
from pathlib import Path
import runpy
import json

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))
S=T['S']
L=T['L']
TEXT='乙亥 乙酉 乙未 乙巳 乙卯 丙辰 丁亥 己亥 庚辰 辛亥 壬子 壬寅 壬辰 壬午 壬申 壬戌'.split()


def audit():
    tables=L['X']['tables']()
    candidates={}
    parents={}
    for k,xy,v in S['plates']():
        if k[2:]=='6':
            r=L['Q']['analyze'](k)
            if '午' in r['raw']:
                candidates[k]=dict(lessons=r['lessons'],positions=r['positions'],raw=r['raw'],
                                    eligible=r['eligible'],books={n:t[k] for n,t in tables.items()})
        for i,h in enumerate('昼夜'):
            z,_=T['mount'](k,i,'A','白')
            seat=S['shift'](z,int(k[2:])-1)
            if S['feeds'](z,k[0]) and S['stage'](z,seat)=='墓':
                parents[k+h]=dict(tiger=z,seat=seat,empty=z in v,
                   alternate={p:'昼夜'[next(j for j in range(2) if T['mount'](k,j,p,'白')[0]==z)]
                              for p in ('B','C')})
    return dict(candidates=candidates,actual={n:sorted(k for k,s in t.items() if s=='午丑申')
                for n,t in tables.items()},parents=parents)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
