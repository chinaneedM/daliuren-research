"""Enumerate only upper signs. No assumptions about the choice of initial transmission."""
import json
from collections import defaultdict

G='甲乙丙丁戊己庚辛壬癸'
Z='子丑寅卯辰巳午未申酉戌亥'
DAYS=[G[i%10]+Z[i%12] for i in range(60)]
SELF=set('辰午酉亥')
X=dict(zip(Z,'卯戌巳子辰申午丑寅酉未亥',strict=True))
PRINT={'子卯':'乙未 丙申 戊申 壬申 辛丑','卯子':'乙丑 丙寅 戊寅 辛未 壬申',
       '酉午':'乙丑 丙寅 戊寅 辛未 壬申','午酉':'壬寅 乙未 丙申 戊申 辛丑'}
FIVE={'甲子':'巳卯','丙子':'申卯','辛丑':'未戌','癸卯':'戌子','辛卯':'未子'}


def seat(d):
    return '寅辰巳未巳未申戌亥丑'[G.index(d[0])]


def up(b,k):
    return Z[(Z.index(b)+k)%12]


def lessons(d,k):
    a,b=seat(d),d[1]
    return ''.join(up(x,k*i) for x in (a,b) for i in (1,2))


def inverse(pair):
    x,y=pair
    # A common rotation exists iff the ordered distance is invariant.
    return {d:(Z.index(x)-Z.index(seat(d)))%12 for d in DAYS
            if (Z.index(y)-Z.index(x)-Z.index(d[1])+Z.index(seat(d)))%12==0}


def audit():
    hits=defaultdict(list)
    pairs={p:{} for p in PRINT}
    for d in DAYS:
        a,b=seat(d),d[1]
        for k in range(12):
            top=lessons(d,k)
            xy=top[::2]
            rec=[d,k,top]
            if xy in pairs:
                pairs[xy][d]=k
            if set(top)<=SELF:
                hits['every'].append(rec)
                hits['different_'+str(len(set(top)))].append(rec)
            if set(xy)<=SELF:
                hits['both'].append(rec)
            if xy in ('子卯','卯子') and all(X[x]==y or X[y]==x for x,y in zip((a,b),xy)):
                hits['both_directions_zi_mao'].append(rec)
            if X[a]+X[b]==xy:
                hits['parallel'].append(rec)
                if a!=b:
                    hits['parallel_distinct'].append(rec)
                if set(xy)==set('子卯'):
                    hits['parallel_zi_mao'].append(rec)
            if a==b and xy[0] in SELF:
                hits['same_self'].append(rec)
    for name in ('parallel_zi_mao','both_directions_zi_mao'):
        hits.setdefault(name,[])
    changes={}
    for p,h in pairs.items():
        if h!=inverse(p):
            raise ArithmeticError(p)
        old=set(PRINT[p].split())
        changes[p]=[sorted(old-set(h)),sorted(set(h)-old)]
    return dict(pair_keys=pairs,printed_only_then_missing=changes,
                counts={k:len(v) for k,v in hits.items()},hits=hits,
                five={d:[p,inverse(p).get(d)] for d,p in FIVE.items()})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
