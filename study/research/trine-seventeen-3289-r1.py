"""Collate the explicit trine lists separately from the sequence and board steps."""
from itertools import permutations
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


FORWARD='亥卯未 未亥卯 寅午戌 酉丑巳 申子辰 子辰申 辰申子'.split()
BACK='未卯亥 卯亥未 亥未卯 戌午寅 午寅戌 寅戌午 酉巳丑 巳丑酉 子申辰 申辰子'.split()


def audit():
    result={}
    for group in ['亥卯未','寅午戌','巳酉丑','申子辰']:
        for p in permutations(group):
            w=''.join(p)
            step=4 if move(w[0],4)==w[1] else -4
            result[w]=dict(step=step,listed='顺' if w in FORWARD else '逆' if w in BACK else None,
                           tables={},offStep={})
    for n,t in L['X']['tables']().items():
        for w,v in result.items():
            keys=[k for k,r in t.items() if r==w]
            v['tables'][n]=keys
            v['offStep'][n]=[k for k in keys if move(w[0],1-int(k[2:]))!=w[1]]
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
