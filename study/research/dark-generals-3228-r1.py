"""Ji-mao: test ordered labels, sets and target positions independently."""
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
    k='己卯11'
    q=L['Q']['analyze'](k)
    up=''.join(i[0] for i in q['lessons'])
    w='亥丑卯'
    fields={'四课':up,'干支初':up[0]+up[2]+w[0],'三传':w,'一三二四':up[::2]+up[1::2]}
    order='贵蛇朱六勾青空白常玄阴后'
    allrows=[]
    for x in Z:
        for d in (1,-1):
            m={c:order[d*(Z.index(c)-Z.index(x))%12] for c in Z}
            a={f:''.join(m[i] for i in s) for f,s in fields.items()}
            allrows.append(dict(origin=x,d=d,labels=a,
                                phase=[j for j,t in zip('昼夜',gods(k,Z)) if t==''.join(m.values())],
                                triplet=a['干支初']=='后六玄',
                                passes=set(a['三传'])==set('后六玄'),
                                quartet=set(a['四课'])==set('蛇玄后六')))
    matches={}
    for n,t in L['X']['tables']().items():
        found=[]
        for key,v in t.items():
            if L['X']['D']['kind'](v)!='三支':
                continue
            a=''.join(x[0] for x in L['Q']['analyze'](key)['lessons'])
            if len(set(v+a))!=6 or set(v+a)!=set(Z[1::2]):
                continue
            z=E['flags'](key,v)
            if not (r(key[0],a[0])==r(key[1],a[2])=='生' and z['mask'][0] in '23'):
                continue
            h=L['Q']['analyze'](key)
            if h['layer']!='无' or r(key[0],v[0])!='克':
                continue
            found.append(dict(key=key,w=v,up=a,gods=gods(key,a[0]+a[2]+v[0])))
        matches[n]=found
    return dict(fields=fields,mask=E['flags'](k,w)['mask'],rows=allrows,matches=matches,
                companion=gods('己亥11','酉'))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
