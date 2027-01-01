"""Bifa 45. Compare explicit directions, six tables and two scopes of lesson positions."""
from pathlib import Path
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
L=A['L']
Z=S['Z']
# label is the mounted noble, not the one underneath it
NAMED={'丁昼':'丑亥酉未巳卯','丁夜':'巳亥卯丑','丙夜':'子戌申午辰寅',
       '癸昼':'丑亥酉未巳卯','癸夜':'未亥巳酉','辛昼':'酉','辛夜':'巳','乙昼':'酉','乙夜':'酉'}


def audit():
    tables=L['X']['tables']()
    cover={}
    overlap={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        p=A['noble'](g)
        move=lambda z:S['shift'](z,1-int(k[2:]))
        if set(xy)==set(p):
            cover[k]=dict(xy=xy,pair=p,void=v,slots=A['T']['D']['A']['gods'](k,xy))
        x,y=xy
        lessons=x+move(x)+y+move(y)
        for i,h in enumerate('昼夜'):
            target=p[i]
            if move(p[1-i])!=target:
                continue
            hit=[j+1 for j,z in enumerate(lessons) if z==target]
            listed=g in '甲戊庚' or b in NAMED.get(g+h,'')
            records={}
            for n,t in tables.items():
                s=t[k]
                known=L['X']['D']['kind'](s)=='三支'
                transmission=True if target in s else False if known else None
                records[n]=dict(s=s,in_three=transmission,
                                in_five=target in xy or transmission,
                                in_seven=bool(hit) or transmission)
            overlap[k+h]=dict(mounted=target,seat=p[1-i],listed=listed,lessons=lessons,hit=hit,
                     void=v,empty=target in v,books=records)
    summary={}
    for n in tables:
        summary[n]={}
        for scope in ['in_three','in_five','in_seven']:
            groups={}
            for key,d in overlap.items():
                outcome=d['books'][n][scope]
                tag=('列' if d['listed'] else '未列')+{True:'见',False:'不见',None:'缺'}[outcome]
                groups.setdefault(tag,[]).append(key)
            summary[n][scope]=groups
    # Verify membership per key, not just totals. Keep all six transmission readings.
    if any(s!=summary['S'] for s in summary.values()):
        raise ValueError('per-key visibility differs across tables')
    filters={}
    for n in tables:
        buckets={}
        for k,r in overlap.items():
            if k[0] in '甲戊庚':
                continue
            word=r['books'][n]['s']
            if L['X']['D']['kind'](word)!='三支':
                raise ValueError((n,k,word))
            slots=''.join(str(i+1) for i,c in enumerate(r['lessons']+word) if c==r['mounted'])
            buckets.setdefault(slots,{'列':[],'未列':[]})['列' if r['listed'] else '未列'].append(k)
        lower_bound=sum(min(len(v['列']),len(v['未列'])) for v in buckets.values())
        scores={}
        for m in range(128):
            allowed=''.join(str(i+1) for i in range(7) if m & (1<<i))
            errors=[k for label,v in buckets.items() for k in v['未列' if set(label)&set(allowed) else '列']]
            scores.setdefault(len(errors),{})[allowed]=errors
        best=min(scores)
        filters[n]=dict(ambiguous={k:v for k,v in buckets.items() if v['列'] and v['未列']},
                        lower_bound=lower_bound,errors=best,optimal=scores[best])
    for r in overlap.values():
        r['books']={n:d['s'] for n,d in r['books'].items()}
    return dict(cover=cover,overlap=overlap,summary=summary['S'],filters=filters)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,separators=(',',':')))
