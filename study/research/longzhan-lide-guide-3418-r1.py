
"""Recompute from the two transcribed S inputs with sky/ground rows, no production chart imports."""
import json
from pathlib import Path
from collections import Counter

Z='子丑寅卯辰巳午未申酉戌亥'
G='甲乙丙丁戊己庚辛壬癸'
H='寅辰巳未巳未申戌亥丑'
RING='贵蛇朱六勾青空白常玄阴后'

def read(stem):
    return json.loads((Path(__file__).resolve().parents[1]/'data'/(stem+'-r1.json')).read_text(encoding='utf8'))


def audit():
    words={a['key']:a['seq'] for a in read('tanyuan-editions-2846')['cells']}
    for k,_,_,_,(word,_),_ in read('tanyuan-full-table-2847')['rows']:
        assert k not in words
        words[k]=word
    assert len(words)==720
    features=Counter()
    branches=dict(zip(G,H))
    tombs=dict(zip(G,'未未戌戌辰辰丑丑辰辰'))
    doors={'卯','酉'}
    mid=set('子卯午酉')
    byGeneral={'前':set('蛇朱六勾青'),'后':set('空白常玄阴后'),'中':{'贵'}}
    roles={a:j for j,group in enumerate(('甲乙寅卯六青','丙丁巳午蛇朱','戊己丑辰未戌贵勾空常','庚辛申酉白阴','壬癸亥子玄后')) for a in group}

    def beats(a,b):
        return (roles[b]-roles[a])%5==2

    for k,w in words.items():
        g,b=k[:2]
        offset=int(k[2:])-1
        ground=Z[offset:]+Z[:offset]
        up=dict(zip(ground,Z))
        down=dict(zip(Z,ground))
        left=up[branches[g]]
        right=up[b]
        u=left+up[left]+right+up[right]
        f=w[0]
        features['upper']+=int(all(v in u for v in w))
        features['literal']+=int(all(v in u+b for v in w))
        features['closed']+=int(''.join(map(up.get,w))==w[1:]+f)
        features['dragon']+=int(b in doors and down[f] in doors)
        features['star']+=int(f=='辰')
        if g in '乙戊己辛壬' and b in mid:
            features['ugly']+=int(f=='丑' and down[f] in mid)
            features['uglyPlus']+=int(right=='丑' or (f=='丑' and down[f] in mid))
        features['sameGhost']+=int(beats(f,g) and roles[f]==2 and f==tombs[g] and
                                   f==left and (Z.index(f)-G.index(g))%2==0)
        features['call']+=int(beats(f,g) and down[f]==tombs[g])
        n=0
        for grid in ('丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯'):
            anchor=down[grid[G.index(g)]]
            j=Z.index(anchor)
            ring=Z[j:]+Z[:j]
            if anchor in '巳午未申酉戌':
                ring=ring[0]+ring[:0:-1]
            gods={up[x]:a for x,a in zip(ring,RING)}
            features['clamp']+=int(beats(down[f],f) and beats(gods[f],f))
            features['inner']+=int(all(beats(z,gods[z]) for z in w))
            features['outer']+=int(all(beats(gods[z],z) for z in w))
            if anchor not in doors:
                continue
            n+=1
            tags=''.join(next(t for t,s in byGeneral.items() if gods[z] in s) for z in u)
            features[tags if tags in ['前前前前','后后后后','前后前后','后前后前'] else 'other']+=1
        features['doors'+str(n)]+=1
    return dict(features)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
