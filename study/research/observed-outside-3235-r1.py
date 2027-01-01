"""Use independently transcribed readings to compare the attribution and the observed first."""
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


X=runpy.run_path(str(Path(__file__).with_name('outside-first-3234-r1.py')))


def audit():
    raw=json.loads((Path(__file__).resolve().parents[1]/'data'/'six-independent-3218-r1.json').read_text(encoding='utf8'))['rows']
    gen=X['audit']()['rows']
    out={}
    for k,b,u,xy,t in entries():
        assert u==raw[k][0]
        assert list(t[x] for x in 'KTDFSY')==raw[k][5:]
        ref=gen.get(k)
        if ref:
            assert u==ref['up']
        for n,w in t.items():
            row=out.setdefault(n,dict(readable=0,compared=0,firstOK=0,wordOK=0,
                                      gaps=[],outside=[],unexpected={},missing={},variants={}))
            if not known(w):
                if ref:
                    row['gaps'].append(k)
                continue
            row['readable']+=1
            outside=w[0] not in u
            if outside:
                row['outside'].append(k)
            expected=bool(ref and not ref['equal'])
            item=dict(up=u,w=w,reference=ref)
            if ref:
                row['compared']+=1
                row['firstOK']+=int(w[0]==ref['w'][0])
                row['wordOK']+=int(w==ref['w'])
                if w!=ref['w']:
                    row['variants'][k]=item
            if outside and not expected:
                row['unexpected'][k]=item
            if expected and not outside:
                row['missing'][k]=item
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
