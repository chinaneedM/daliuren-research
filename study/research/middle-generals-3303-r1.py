"""Scan all general rotations first, then condition on actual noble pairs and witnesses."""
from collections import Counter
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


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

G='贵蛇朱六勾青空白常玄阴后'
SETS=['阴六','后朱阴六','朱玄阴六']


def audit():
    layouts={}
    for i in range(12):
        for step in (1,-1):
            word=''.join(G[(i+3*j*step)%12] for j in range(4))
            layouts[word]=[''.join(g for g in word if g in s) for s in SETS]
    stats={}
    rows={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not middle(w) or k[1] not in M:
                continue
            for p,pairs in L['PROFILES'].items():
                pair=pairs.split()[L['ST'].index(k[0])]
                for at,y in enumerate(pair):
                    pos=Z.index(y)
                    ground=Z[(pos+int(k[2:])-1)%12]
                    sign=1 if ground in '亥子丑寅卯辰' else -1
                    word=''.join(G[(sign*(Z.index(z)-pos))%12] for z in w)
                    assert word==gods(k,w,p)[at]
                    label=k+'昼夜'[at]
                    rule=stats.setdefault(n,{}).setdefault(p,{})
                    for s in SETS:
                        counts=rule.setdefault(s,Counter())
                        counts['total']+=1
                        counts['first']+=int(word[0] in s)
                        counts['any']+=int(bool(set(word)&set(s)))
                        counts['all']+=int(set(word)<=set(s))
                        if set(word)<=set(s):
                            assert s==SETS[2] and k.endswith('7') and set(word)==set('玄六')
                    if p=='A':
                        record=rows.setdefault(label,dict(transfers=w,generals=word,tables=''))
                        assert word==record['generals'] and w==record['transfers']
                        record['tables']+=n
    return dict(layouts=layouts,stats=stats,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
