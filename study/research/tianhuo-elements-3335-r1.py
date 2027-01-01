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

PH=S['E']
# Anchor is today's stem (今) or previous stem (昨); variants kept distinct.
TESTS=['今庚辛火','昨庚辛火','昨丙丁水','昨戊己木','昨戊己水','今壬癸土','今甲乙金']


def audit():
    result={}
    items=list(entries())
    for rule in TESTS:
        when,a,b,element=rule
        for f in ['stem','reverseStem']:
            rows={}
            for k,base,u,xy,t in items:
                p=previous(k)
                if (k if when=='今' else p)[0] not in (a,b) or not features(k)[f]:
                    continue
                rows[k]=dict(previous=p,up=u,prevHome=H[p[0]],tables=t)
            stats={}
            for key in 'KTDFSY':
                groups={a:[] for a in ['first','prevHomeFirst','prevHomeAboveFirst','any','unknown']}
                for k,x in rows.items():
                    w=x['tables'][key]
                    if not known(w):
                        groups['unknown'].append(k)
                        continue
                    if any(PH[z]==element for z in w):
                        groups['any'].append(k)
                    if PH[w[0]]==element:
                        groups['first'].append(k)
                        if w[0]==x['prevHome']:
                            groups['prevHomeFirst'].append(k)
                        if w[0]==move(x['prevHome'],1-int(k[2:])):
                            groups['prevHomeAboveFirst'].append(k)
                stats[key]=groups
            result[rule+f]=dict(rows=rows,stats=stats)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
