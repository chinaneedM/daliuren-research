"""Bifa 59. Compare the stated conjunction with weaker conditions."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']


def audit():
    tables=L['X']['tables']()
    out={}
    for name in ['水土','火土']:
        cases={}
        for k,xy,v in S['plates']():
            cap='辰丑戌未'[S['Z'].index(k[1])%4]
            if xy[0]!=cap:
                continue
            tomb=cap=='戌' if name=='火土' and k[0] in '戊己' else S['stage'](k[0],cap)=='墓'
            words={n:t[k] for n,t in tables.items()}
            first={n:(s[0]==cap if L['X']['D']['kind'](s)=='三支' else None)
                   for n,s in words.items()}
            cases[k]=dict(xy=xy,cap=cap,tomb=tomb,empty=cap in v,words=words,first=first)
        out[name]=cases
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
