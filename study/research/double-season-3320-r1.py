"""Do not transplant the count atop a list into the list. The ground is the inverse shift."""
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

SEASON={'酉午':(8,'乙卯 丁卯 己卯 辛卯 癸卯 庚午 戊午 壬午'),
        '午酉':(12,'甲子 丙子 丁酉 己酉 庚子 壬子 癸酉 辛酉'),
        '卯子':(3,'戊子 辛酉 己酉'),
        '子卯':(7,'丁卯 丁丑 丁酉 辛卯 丙午 己卯')}
LONG={'午':'丁丑 丁亥 己卯 甲子 癸酉 丙子 己丑 丁酉 庚子 己酉 壬子 辛酉',
      '酉':'乙卯 庚午 己卯 壬午 辛卯 癸卯 戊午 丁卯',
      '子':'己卯 丁卯 丁丑 己丑 辛卯 丁酉 丙子',
      '卯':'戊子 己酉 辛酉 癸酉 乙酉 丁酉'}


def audit():
    out={}
    for k,b,u,x,t in entries():
        j=int(k[2:])
        if j not in [4,7,10]:
            continue
        for n,w in t.items():
            a=out.setdefault(n,dict(pairs={},reverse={},missing=[]))
            if not known(w):
                a['missing'].append(k)
                continue
            if w[0] not in M:
                continue
            pair=w[0]+move(w[0],j-1)
            where='reverse' if j==7 else 'pairs'
            a[where].setdefault(pair,{})[k]=w
    for n,q in out.items():
        q['comparisons']={}
        q['long']={}
        for ab,(count,days) in SEASON.items():
            keys=set(k[:2] for k in q['pairs'].get(ab,{}))
            listed=days.split()
            q['comparisons'][ab]=dict(caption=count,days=listed,
                    both=sorted(set(listed)&keys),listedOnly=sorted(set(listed)-keys),
                    computedOnly=sorted(keys-set(listed)))
        for a,s in LONG.items():
            q['long'][a]={}
            for day in s.split():
                q['long'][a][day]=[ab for mode in ('pairs','reverse') for ab,keys in q[mode].items()
                                    if ab[0]==a and day in [k[:2] for k in keys]]
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
