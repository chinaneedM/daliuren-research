"""Compare manual title metadata with every ordered pair in the six readings."""
from collections import Counter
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


def end(g):
    return {'六后':'狡童','后六':'泆女'}.get(g[::2],'')


def regular(w,d):
    return all(move(a,d)==b for a,b in zip(w,w[1:]))

TITLES={
    '甲子5':(179,'狡童泆女'),
    '甲子11':(290,'狡童'),
    '乙丑9':(474,'狡童'),
    '丙寅5':(622,'狡童'),
    '庚午5':(1600,''),
    '辛未5':(1785,'狡童'),
    '壬申3':(1942,'泆女'),
    '壬申5':(1983,'狡童'),
    '甲戌5':(2496,''),
    '甲戌9':(2584,'泆女'),
    '甲戌11':(2630,'泆女'),
    '乙亥3':(2687,'泆女'),
    '乙亥5':(2707,'泆女'),
    '丙子5':(2863,'泆女'),
    '戊寅5':(3262,'泆女'),
    '戊寅11':(3388,'狡童'),
    '己卯5':(3510,'泆女'),
    '己卯9':(3590,''),
    '辛巳9':(4099,'狡童'),
    '辛巳11':(4136,''),
    '甲申5':(4719,'狡童'),
    '甲申11':(4831,''),
    '戊子11':(5759,'泆女'),
    '庚寅5':(6028,'狡童'),
    '庚寅11':(6117,''),
    '辛卯11':(6316,'泆女'),
    '壬辰5':(6426,'狡童'),
    '甲午5':(6876,'狡童'),
    '甲午9':(6948,'泆女'),
    '甲午11':(6984,'狡童'),
    '乙未9':(7168,'狡童'),
    '戊戌9':(7833,'泆女'),
    '戊戌11':(7870,'泆女'),
    '己亥3':(7947,''),
    '己亥5':(7988,''),
    '己亥9':(8066,''),
    '庚子11':(8274,''),
    '辛丑9':(8421,'狡童'),
    '辛丑10':(8436,''),
    '壬寅11':(8659,'泆女'),
    '甲辰5':(9041,'狡童'),
    '甲辰11':(9170,'狡童'),
    '乙巳9':(9364,''),
    '丙午5':(9512,'泆女'),
    '丙午11':(9623,''),
    '戊申11':(10015,'泆女'),
    '己酉3':(10075,'狡童'),
    '己酉9':(10160,'狡童'),
    '庚戌11':(10361,''),
    '辛亥11':(10547,'泆女'),
    '壬子11':(10725,'泆女'),
    '甲寅5':(10977,'狡童'),
    '甲寅11':(11064,''),
    '乙卯5':(11153,'泆女'),
    '乙卯9':(11211,''),
    '丙辰11':(11452,''),
    '戊午5':(11862,'狡童'),
    '戊午9':(11954,'狡童'),
    '己未5':(12128,'狡童'),
    '己未9':(12204,'狡童'),
    '庚申11':(12468,'泆女'),
    '辛酉11':(12696,'泆女'),
    '壬戌3':(12774,'泆女'),
}


def audit():
    rows={}
    stats={}
    pool=set()
    for k,b,u,x,t in entries():
        if k not in TITLES:
            assert all(not known(w) or not any(map(end,gods(k,w))) for w in set(t.values()))
            continue
        line,title=TITLES[k]
        examples={}
        for n,w in t.items():
            if not known(w):
                examples[n]=None
                continue
            g=gods(k,w)
            labels=''.join(map(end,g))
            examples[n]=dict(w=w,g=list(g),labels=labels)
            if labels:
                pool.add(k)
                assert len(labels)==2
                mode=('absent' if not title else 'double' if len(title)==4 else
                      'same' if title==labels else 'reverse')
                c=stats.setdefault(n,Counter())
                c[mode]+=1
                c['keys']+=1
        rows[k]=dict(line=line,title=title,tables=examples)
    return dict(stats=stats,pool=sorted(pool),supplement=sorted(set(TITLES)-pool),rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
