"""Window-limited modern civil calendar checks. No instant is inferred from the term day."""
from datetime import date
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


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

G='甲乙丙丁戊己庚辛壬癸'
H=L['Q']['HOMES']


def previous(k):
    return G[G.index(k[0])-1]+move(k[1],-1)


def features(k):
    a,b=k[:2]
    c,d=previous(k)
    shift=1-int(k[2:])
    return dict(stem=move(H[c],shift)==H[a],branch=move(d,shift)==b,
                reverseStem=move(H[a],shift)==H[c],reverseBranch=move(b,shift)==d)

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
TERMS={2:{1907:5,1930:4,1941:4,1953:4,1964:5,1976:5,1987:4,2010:4,
          2021:3,2033:3,2044:4,2056:4,2067:4,2090:3},
       8:{1923:8,1946:8,1957:8,1980:7,2003:8,2026:7,2037:7,2060:7,2083:7}}
NEW_YEAR={1907:213,1930:130,1964:213,1987:129,2010:214,2033:131,2067:214,2090:130}
RULES={'甲申':('子亥',12),'乙酉':('子戌',11),'癸丑':('午申',3)}


def audit():
    plates={k:t for k,b,u,x,t in entries()}
    all_rows={}
    scanned=0
    for month,days in [(2,[3,4,5]),(8,[7,8,9])]:
        for y in range(1901,2101):
            for d in days:
                scanned+=1
                dt=date(y,month,d)
                n=C['cycle'](C['jdn'](dt)+49)
                assert n==C['cycle']((dt-date(2000,1,7)).days)
                if n not in (['甲申','乙酉'] if month==2 else ['癸丑']):
                    continue
                term=TERMS[month][y]
                row=dict(name=n,term=term,offset=d-term)
                if d==term:
                    jh,q=RULES[n]
                    k=n+str(q)
                    assert move(jh[1],1-q)==jh[0]
                    row.update(k=k,dayBefore=previous(k),flags=features(k),generalHour=jh,
                               readings=plates[k])
                    if month==2:
                        m,l=divmod(NEW_YEAR[y],100)
                        first=date(y,m,l)
                        row.update(newYear=str(first),sinceNewYear=(dt-first).days)
                all_rows[str(dt)]=row
    return dict(scanned=scanned,rows=all_rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
