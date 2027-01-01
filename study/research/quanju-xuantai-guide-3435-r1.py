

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
    trines='申子辰 寅午戌 亥卯未 巳酉丑'.split()
    side='亥子丑 巳午未 寅卯辰 申酉戌'.split()
    horses=dict(zip(Z,'寅亥申巳'*3))
    returns={}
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
        tri=any(set(w)==set(p) for p in trines)
        fixed=any(set(w)==set(p) for p in side)
        wood=set(w)==set('亥卯未')
        meng=set(w)<=set('寅巳申亥')
        earth=set(w)<=set('辰戌丑未')
        flags=dict(tri=tri,side=fixed,wood=wood,earth=earth,chen=earth and f=='辰',
            wood_forbidden=wood and g in '甲戊丙庚',
            side_forbidden=set(w)==set('寅卯辰') and g in '甲戊丙庚',
            meng=meng,horse=meng and horses[b] in w,
            wealth=meng and beats(g,f),all_four=set('寅巳申亥')<=set(u+w) and meng)
        for name,flag in flags.items():
            features[name]+=int(flag)
        for tag,p in zip('水火木金',trines):
            features[tag]+=int(set(w)==set(p))
        for label,code in zip('昼夜',['丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯']):
            start=code[G.index(g)]
            sign=-1 if down[start] in '巳午未申酉戌' else 1
            def gods(letters):
                return ''.join(RING[sign*(Z.index(z)-Z.index(start))%12] for z in letters)
            t=gods(w)
            if tri:
                assert ('六' in t)==('后' in t)==('白' in t)
                assert not ('六' in t and '玄' in t)
                join={i for i,z in enumerate(w) for a in (left,right)
                      if (Z.index(a)+Z.index(z))%12==1}
                features['both']+=int(bool(join) and '六' in t)
                features['together']+=int(any(t[i]=='六' for i in join))
            if meng:
                features['three']+=int(set('玄朱勾')<=set(t+gods(u)))
                if t[0]=='后' and beats(g,f):
                    returns[k]=[label,w,t]
            if earth and f=='辰':
                features['earth_generals']+=int(t[0] in '空贵勾常')
    return dict(all=len(words),features=dict(features),queen=returns)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
