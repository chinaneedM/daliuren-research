"""Bifa 82. Test actual void, sitting over void and explicit dependence separately."""
from pathlib import Path
from collections import Counter
import json
import runpy

M=runpy.run_path(str(Path(__file__).with_name('mu-chains-3072-r1.py')))
S=M['S']
Z=M['Z']


def status(k,s,gap):
    seats=''.join(M['MOVE'](x,int(k[2:])-1) for x in s)
    marks=''.join(str(int(u in gap)+2*int(v in gap)) for u,v in zip(s,seats))
    return dict(word=s,seats=seats,void=gap,marks=marks)


def checks(r):
    p,m,z=map(int,r['marks'])
    return dict(strict=bool(m&z&1),wide=bool(m and z),
                solid=not p and bool(m and z),successor=not p and bool(m&1) and z==2,
                link=not p and bool(m&1) and z==2 and r['seats'][2]==r['word'][1],
                cut=not p and bool(m&1) and not z,
                equal=len(set(r['word']))==1)


def audit():
    result={}
    basic={k:(xy,v) for k,xy,v in S['plates']()}
    for n,t in M['X']['tables']().items():
        rows={k:status(k,s,basic[k][1]) for k,s in t.items() if M['X']['D']['kind'](s)=='三支'}
        flags={k:checks(r) for k,r in rows.items()}
        hits={f:[k for k in sorted(rows) if flags[k][f]] for f in next(iter(flags.values()))}
        daily=Counter(k[:2] for k in hits['solid'])
        per_mode={}
        for f,keys in hits.items():
            frequencies=Counter(k[:2] for k in keys)
            per_mode[f]=dict(maximum=max(frequencies.values()),at_least_three=sum(
                v>=3 for v in frequencies.values()),five=sorted(k for k,v in frequencies.items() if v==5))
        result[n]=dict(daily_modes=per_mode,counts={f:len(v) for f,v in hits.items()},daily=dict(sorted(daily.items())),
                       peak=max(daily.values()),wide_patterns=dict(Counter(rows[k]['marks'] for k in hits['wide'])),
                       cases={k:rows[k] for k in sorted(rows) if any(flags[k].values())})
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,separators=(",",":")))
