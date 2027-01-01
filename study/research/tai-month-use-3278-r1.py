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

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'

from collections import Counter
M=set('寅巳申亥')
V=dict(zip('戊己庚辛壬癸','子子卯卯午午'))


def audit():
    out={}
    for k,b,u,x,t in entries():
        g=k[0]
        if g not in V:
            continue
        a=V[g]
        assert r(g,a)=='克' and a not in M
        for n,w in t.items():
            d=out.setdefault(n,dict(counts=Counter(),uses={},outside={},examples=[],mengQueen=[],lessonMatches=[]))
            if not known(w):
                d['counts']['缺']+=1
                continue
            q=d['counts']
            if x[0]==a:
                q['干上']+=1
            if w[0]==a:
                q['用']+=1
                tags=gods(k,a)
                d['uses'][k]=[w,x,tags]
                if x[0]==a:
                    q['同见']+=1
                if '后' in tags:
                    q['初乘后局']+=1
                    d['examples'].append(k)
            if set(w)<=M:
                if r(g,w[0])=='克' and '后' in gods(k,w[0]):
                    q['孟财乘后']+=1
                    d['mengQueen'].append([k,w,gods(k,w[0])])
                if a in u:
                    q['孟四课见']+=1
                    d['lessonMatches'].append([k,u,w])
                loc=E['flags'](k,a)['seats']
                d['outside'][k]=[w,a,loc,gods(k,a)]
                q['孟']+=1
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
