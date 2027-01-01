"""Independent rotation and explicit seasonal lists. Shared input is the transcribed S triple."""
import json
from pathlib import Path
from collections import Counter

Z='子丑寅卯辰巳午未申酉戌亥'
G='甲乙丙丁戊己庚辛壬癸'
H='寅辰巳未巳未申戌亥丑'
GROUPS=['亥卯未','寅午戌','申子辰','巳酉丑','申子辰']
WEAK={'春':'辰戌丑未申酉','夏':'申酉亥子','秋':'寅卯巳午','冬':'巳午辰戌丑未'}
FOES={'亥子':'巳午','寅卯':'辰戌丑未','巳午':'申酉','辰戌丑未':'亥子','申酉':'寅卯'}


def load(name):
    return json.loads((Path(__file__).resolve().parents[1]/'data'/(name+'-r1.json')).read_text(encoding='utf8'))


def audit():
    t=load('tianyu-homes-3341')
    f=load('tianhuo-directions-3331')['positive']
    c=load('tianyu-seasons-3338')['rows']
    count={q:Counter() for q in '孟仲季'}
    matched=set()
    hot=set()
    strict=[]
    for i in range(60):
        d=G[i%10]+Z[i%12]
        group=GROUPS[(i%10)//2]
        for j in range(12):
            k=d+str(j+1)
            ground=Z[j:]+Z[:j]
            above=dict(zip(ground,Z))
            below=dict(zip(Z,ground))
            assert above[below['辰']]=='辰'
            yes=[above[H[i%10-1]]==H[i%10],above[Z[i%12-1]]==Z[i%12],
                 below[H[i%10-1]]==H[i%10],below[Z[i%12-1]]==Z[i%12]]
            if any(yes):
                hot.add(k)
                assert yes==[f[k]['flags'][a] for a in ['stem','branch','reverseStem','reverseBranch']]
            g=below['辰']
            if g not in group:
                continue
            matched.add(k)
            q='孟仲季'[group.index(g)]
            w=t[k]['tables']['S']
            assert q==t[k]['group'] and g==t[k]['gang']
            assert (q=='孟')==(k in c)
            if q=='孟':
                assert w==c[k]['tables']['S']
            lo=below[w[0]]
            foe=any(lo in a and w[0] in b for a,b in FOES.items())
            v=t[k]['view']['S']
            assert lo==v['lower'] and foe==v['enemy']
            assert ''.join(s for s,z in WEAK.items() if w[0] in z)==v['season']
            for s,z in WEAK.items():
                if w[0] in z:
                    count[q]['weak']+=1
                    count[q]['enemy']+=int(foe)
                    count[q]['tombIn']+=int(group[-1] in w)
                    count[q]['strict']+=int(foe and w[0]==group[-1])
                    if foe and w[0]==group[-1]:
                        strict.append(k+s)
    assert hot==set(f) and matched==set(t)
    return dict(tianhuo=len(hot),tianyu=len(matched),counts=count,strict=sorted(strict))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
