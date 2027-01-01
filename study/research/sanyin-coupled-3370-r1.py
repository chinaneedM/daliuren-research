from pathlib import Path
from collections import Counter
import json
import runpy

Q=runpy.run_path(str(Path(__file__).with_name('sanyin-guichou-3367-r1.py')))
Z=Q['Z']
gods=Q['gods']
move=Q['P']['move']


def audit():
    hits={}
    totals={}
    for k,b,u,x,t in Q['entries']():
        w=t['S']
        assert Q['P']['known'](w)
        tops=gods(k,x)
        firsts=gods(k,w)
        for i in (0,1):
            q=Q['seat'](k,Q['P']['take'](k,'A',i))
            back=set(tops[i])<=set('白常玄阴后')
            for offset in (0,1):
                f=str(offset)
                ct=totals.setdefault(f,Counter())
                for n in range(1,13):
                    j=move('子',offset-n)
                    h=Q['seat'](k,j)
                    if i!=int(h not in '卯辰巳午未申'):
                        continue
                    assert Q['P']['jia'](k,h)==j
                    ct['all']+=1
                    if q not in '巳午未申酉戌' or not back:
                        continue
                    ct['reverseBack']+=1
                    if firsts[i][0] not in '白玄':
                        continue
                    ct['tigerOrDark']+=1
                    states=Q['state'](w,n)
                    if states[0] not in '死囚':
                        continue
                    case=Q['config'](k,n,'A',j)
                    case['p']='A'
                    a=Q['tests'](k,x,w,case)
                    assert a['main']
                    key=k+'/'+str(n)+'/'+h
                    hits[key]=[offset,j,w,firsts[i],states,a['years']]
                    for method,ok in [('main',True),('both',a['both']),('opposed',a['opposed']),
                                      ('joint',a['both'] and a['opposed'])]:
                        if ok:
                            ct[method]+=1
                            ct[method+'Years']+=len(a['years'])
    return dict(totals=totals,hits=hits)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
