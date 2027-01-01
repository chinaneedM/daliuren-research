"""Bifa 15. Preserve positional multiplicity and test fixed counting rules."""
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

from itertools import product


def audit():
    a=E['probe'](['丁未4','丁未7'])
    out={}
    for k,plate in a.items():
        up=plate['tops']['word']
        low=''.join(q[1] for q in plate['lessons'])
        for n,rec in plate['words'].items():
            if 'word' not in rec:
                continue
            w=rec['word']
            parts=dict(lower=low,upper=up,word=w)
            rows={}
            for i,time in enumerate('昼夜'):
                g1,g2=gods(k,up)[i],gods(k,w)[i]
                pieces={**parts,'lessons':g1,'path':g2}
                earth={p:sum(S['E'][HOME.get(c,c)]=='土' for c in u) for p,u in pieces.items()}
                # Concentrate only on occurrences of the branch above the day stem.
                main=up[0]
                loc=[j for j,c in enumerate(up+w) if c==main]
                assoc=''.join((g1+g2)[j] for j in loc)
                rows[time]=dict(pieces=pieces,earth=earth,main=main,times=len(loc),assoc=assoc,
                                focused=len(loc)+sum(S['E'][HOME[c]]=='土' for c in assoc),
                                full=sum(earth.values())-earth['lower'])
            fixed={}
            for bits in product([0,1],repeat=5):
                cols=[c for c,b in zip(pieces,bits) if b]
                vals=[sum(v['earth'][c] for c in cols) for v in rows.values()]
                fixed['+'.join(cols)]=vals
            out[k+n]=dict(rows=rows,schemes=fixed)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
