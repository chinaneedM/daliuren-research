from pathlib import Path
import json
import runpy
from collections import Counter

Q=runpy.run_path(str(Path(__file__).with_name('sanyin-guichou-3367-r1.py')))
Z=Q['Z']
move=Q['P']['move']
GOOD={'a':'贵六青常阴后','b':'贵朱六青常后'}
BAD='蛇勾白玄'
FRONT='蛇朱六勾青'
BACK='白常玄阴后'


def audit(reverse=False):
    rows={}
    counts={str(j):Counter() for j in [0,1]}
    side=BACK if reverse else FRONT
    for k,b,u,x,t in Q['entries']():
        w=t['S']
        gs=Q['gods'](k,w)
        for i in (0,1):
            g=Q['P']['take'](k,'A',i)
            if (Q['seat'](k,g) in '巳午未申酉戌')!=reverse:
                continue
            seq=gs[i]
            pos,neg=(0,2) if reverse else (2,0)
            choices=''.join(a for a,s in GOOD.items() if seq[pos] in s)
            for m in range(1,13):
                states=Q['state'](w,m)
                for off,ct in counts.items():
                    j=move('子',int(off)-m)
                    h=Q['seat'](k,j)
                    if int(h not in '卯辰巳午未申')!=i:
                        continue
                    ct['direction']+=1
                    if not choices or seq[neg] not in BAD:
                        continue
                    ct['sign']+=1
                    if states[pos] not in '旺相' or states[neg] not in '休囚死':
                        continue
                    for a in choices:
                        ct[a+'Before']+=1
                        if seq[2] in side and states[neg]!='休':
                            ct[a+'End']+=1
                        if seq[2] in side and states[neg]!='休' and states[pos]=='旺':
                            ct[a+'Strong']+=1
                        if seq[2] in side:
                            ct[a+'Rest']+=1
                        if states[neg]!='休' and any(z in side for z in seq[1:]):
                            ct[a+'Any']+=1
                        if seq[2] in side and states[neg]!='休' and seq[0] in (FRONT if reverse else BACK):
                            ct[a+'Cross']+=1
                    rows[k+'/'+str(m)+'/'+h]=[int(off),j,g,seq,w,states,choices]
    return dict(counts=counts,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
