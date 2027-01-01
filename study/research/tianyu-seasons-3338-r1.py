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

PH=S['E']
BIRTH=dict(zip('木火土金水','亥寅申巳申'))
TOMB=dict(zip('木火土金水','未戌辰丑辰'))


def seat(k,z):
    return move(z,int(k[2:])-1)

SEASONS='春夏秋冬土'
LORDS='甲丙庚壬戊'


def state(lord,z):
    return {'克':'死','受克':'囚','生':'相','受生':'休','同':'旺'}[r(lord,z)]


def audit():
    rows={}
    for k,b,u,x,t in entries():
        ph=PH[k[0]]
        if seat(k,'辰')!=BIRTH[ph]:
            continue
        branches={}
        for z in sorted(set(w[0] for w in t.values() if known(w))):
            y=seat(k,z)
            branches[z]=dict(lower=y,enemy=r(y,z)=='克',tomb=z==TOMB[ph],
                        tombAny={a:(TOMB[ph] in w if known(w) else None) for a,w in t.items()},
                        day=state(k[0],z),seasons=''.join(state(a,z) for a in LORDS))
        rows[k]=dict(tables=t,gang=seat(k,'辰'),up=u,variants=branches)
    stats={}
    for table in 'KTDFSY':
        totals={}
        for season in SEASONS:
            counts=dict(unknown=0,neither=0,dayOnly=0,seasonOnly=0,both=0,dead=0,captive=0,
                        tomb=0,enemy=0,strict=0,withTombInTriple=0)
            for k,x in rows.items():
                w=x['tables'][table]
                if not known(w):
                    counts['unknown']+=1
                    continue
                v=x['variants'][w[0]]
                a=v['day'] in '死囚'
                c=v['seasons'][SEASONS.index(season)]
                b=c in '死囚'
                counts[['neither','dayOnly','seasonOnly','both'][int(a)+2*int(b)]]+=1
                if b:
                    counts['dead' if c=='死' else 'captive']+=1
                    counts['tomb']+=v['tomb']
                    counts['enemy']+=v['enemy']
                    counts['strict']+=v['tomb'] and v['enemy']
                    counts['withTombInTriple']+=v['tombAny'][table]
            totals[season]=counts
        stats[table]=totals
    return dict(lords=dict(zip(SEASONS,LORDS)),stats=stats,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
