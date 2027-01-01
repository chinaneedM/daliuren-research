"""Bifa 52. Dragon head at Yin, or the noble at Yin with three day ghosts."""
from pathlib import Path
import runpy
import json

H=runpy.run_path(str(Path(__file__).with_name('gate-first-3107-r1.py')))
A=H['A']
T=H['T']
L=H['L']
S=H['S']


def audit():
    tables=L['X']['tables']()
    gate={}
    triples={n:{} for n in tables}
    named={}
    for k,xy,v in S['plates']():
        pair=A['noble'](k[0])
        seats=A['R']['voids'](k,pair)['seats']
        if k[2:]=='11':
            gate[k]=dict(xy=xy,void=v,heaven=''.join(h for h,z in zip('昼夜',seats) if z=='亥'),
                         read={n:t[k] for n,t in tables.items()})
        if '寅' not in seats:
            continue
        i=seats.index('寅')
        key=k+'昼夜'[i]
        for n,t in tables.items():
            word=t[k]
            if L['X']['D']['kind'](word)=='三支' and all(S['relations'](x,k[0])=='克' for x in word):
                triples[n][key]=dict(word=word,noble=pair[i],void=v,xy=xy)
        if k[0] in '壬癸' and k[2:]=='10':
            named[k]=dict(xy=xy,void=v,read={n:t[k] for n,t in tables.items()})
    return dict(gate=gate,triples=triples,named=named)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
