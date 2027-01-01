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

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
WAYS={'直':'','五':'奎井张翼氐','六':P['HOLD']}

CASES={'己酉':(1,[12,21,22],'卯子'),'庚戌':(9,[14],'戌卯')}


def audit():
    plates=list(entries())
    result={}
    for day,(m,dates,pair) in CASES.items():
        z,seat=pair
        rows=[]
        for k,b,u,x,t in plates:
            if not k.startswith(day):
                continue
            q=int(k[2:])
            hours={j:move(j,q-1) for j in Z}
            rows.append(dict(k=k,up=u,tables=t,initial={a:(w[0]==z if known(w) else None)
                        for a,w in t.items()},hours=hours,gang=move('辰',q-1),seat=move(z,q-1)))
        q=next(r for r in rows if r['seat']==seat)
        obs={}
        for d in dates:
            trial={}
            for tag,h in WAYS.items():
                star,p=P['predict'](h)[m,d]
                lower=move(p,int(q['k'][2:])-1)
                trial[tag]=dict(star=star,z=p,seat=lower,cardinal=lower in M,
                                initial=p==q['tables']['S'][0])
            obs[str(d)]=dict(variants=trial,listed=sorted(p for mm,dd,p in P['targets']()
                                                          if (mm,dd)==(m,d)))
        result[day]=dict(month=m,pair=pair,required=q['k'],rows=rows,obs=obs)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
