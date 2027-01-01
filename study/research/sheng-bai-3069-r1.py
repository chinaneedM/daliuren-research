"""Bifa 77. Distinguish the recipient of each relation from its position."""
import json
import runpy
from pathlib import Path

H=runpy.run_path(str(Path(__file__).with_name('harm-four-3067-r1.py')))
Q=H['Q']
Z=H['Z']
E=H['E']
ST=H['ST']
PHASE='木火土金水'
START='亥寅申巳申'
STAGE='生败带官旺衰病死墓绝胎养'
CROSS='辛卯亥辰 庚戌巳未 庚子酉丑 庚午卯丑 丁酉丑卯 己酉辰午 辛巳卯戌 辛亥酉戌 壬午寅酉'.split()
OWN='丙寅寅 丁酉寅 庚午辰 庚子辰 庚戌辰 庚申辰 丙寅卯子 丁卯卯亥 乙卯子亥 己巳巳卯 丙子寅酉 丙午寅卯'.split()
FREE='甲子 乙亥 丙寅 丁卯 戊午 己巳 庚辰 辛未 壬申 癸酉'.split()


def shift(x,d):
    return Z[(Z.index(x)+d)%12]


def stage(u,v,earth='申'):
    start=earth if E[u]=='土' else START[PHASE.index(E[u])]
    return STAGE[(Z.index(v)-Z.index(start))%12]


def feeds(u,v):
    return (PHASE.index(E[v])-PHASE.index(E[u]))%5==1


def relations(u,v):
    return ('生' if feeds(u,v) else '克' if Q['CONQUERS'][E[u]]==E[v] else '同'
            if E[u]==E[v] else '受生' if feeds(v,u) else '受克')


def plates():
    for i in range(60):
        day=ST[i%10]+Z[i%12]
        gap=shift(day[1],-(i%10))
        void=shift(gap,-2)+shift(gap,-1)
        for j in range(1,13):
            k=day+str(j)
            tops=H['geometry'](k)['tops']
            yield k,tops,void


def audit():
    cross,own,free={},{},{}
    details={}
    for k,tops,void in plates():
        g,b=k[:2]
        x,y=tops
        if feeds(x,b) and feeds(y,g):
            cross[k]=tops
        if feeds(x,g) and feeds(y,b):
            own[k]=tops
        if x==b and feeds(x,g):
            free[k]=tops
        for kind,words in [('cross',CROSS),('own',OWN)]:
            for w in words:
                if not (k.startswith(w[:2]) and tops.startswith(w[2:])):
                    continue
                if k not in (cross if kind=='cross' else own):
                    raise ValueError((kind,w,k))
                details[w]=dict(key=k,tops=tops,void=void,kind=kind,
                    cells={pos+ref:dict(relation=relations(u,v),stage=stage(v,u),
                                       fire_earth=stage(v,u,'寅'),empty=u in void)
                           for pos,u in zip('XY',tops) for ref,v in zip('干支',k[:2])})
    if len(details)!=len(CROSS)+len(OWN):
        raise ValueError('printed coordinate')
    return dict(cross=cross,own=own,both=sorted(set(cross)&set(own)),free=free,
                extra_free=[k for k in free if k[:2] not in FREE],details=details)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
