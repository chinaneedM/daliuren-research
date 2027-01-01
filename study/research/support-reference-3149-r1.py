"""Vary a single annual/natal reference, not a pair of invented people."""
from pathlib import Path
import json
import runpy

M=runpy.run_path(str(Path(__file__).with_name('support-chain-3148-r1.py')))
S=M['S']
Z=M['Z']


def audit():
    out={}
    for n,t in M['audit']()['books'].items():
        for k,r in t.items():
            if r['kind'] not in ('生','克'):
                continue
            c=r['word'][-1]
            key=k+'-'+c
            if key not in out:
                pairs={}
                for b in Z:
                    h=S['shift'](b,1-int(k[2:]))
                    marks=''.join(s if s in '克生' else '-' for s in
                                  [M['rel'](b,c),M['rel'](h,c)])
                    pairs.setdefault(marks,[]).append(b+h)
                out[key]=dict(kind=r['kind'],pairs=pairs,books=[])
            out[key]['books'].append(n)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
