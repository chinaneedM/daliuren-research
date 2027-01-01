"""Bifa 90. Four controls and a like-return shape outside seventh boards."""
from pathlib import Path
import json
import runpy

R=runpy.run_path(str(Path(__file__).with_name('fan-void-3084-r1.py')))
W=R['W']
L=R['L']
KEYS='己丑4 庚寅5 庚寅11 癸未12'.split()


def audit():
    out={}
    for name,t in L['X']['tables']().items():
        cards={}
        strict=[]
        shape=[]
        linked=[]
        for k,s in t.items():
            if L['X']['D']['kind'](s)!='三支':
                continue
            xy=L['tops'](k)
            if k[2:]!='7' and s[0]==s[2] and R['F']['opposite'](s[0])==s[1]:
                shape.append(k)
                if set(s)==set(xy):
                    linked.append(k)
            if k not in KEYS and xy[0]!='辰':
                continue
            g={pr:W['D']['A']['gods'](k,xy+s,pr) for pr in L['PROFILES']}
            gate=s[0] in '辰戌' and s[0] in xy
            if xy[0]=='辰' and gate:
                for i,word in enumerate(g['A']):
                    if word[0] in '青六':
                        strict.append(k+'昼夜'[i])
            if k in KEYS:
                cards[k]=dict(xy=xy,gate=gate,g=g,**R['voids'](k,s))
        out[name]=dict(cards=cards,strict=sorted(strict),shape=sorted(shape),linked=sorted(linked))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
