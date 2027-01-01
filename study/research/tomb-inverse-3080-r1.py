"""Bifa 87-88. Inverse rotation, competing tomb assignments and two kinds of void."""
from pathlib import Path
import json
import runpy

D=runpy.run_path(str(Path(__file__).with_name('five-war-3079-r1.py')))
S=D['S']
L=D['L']
Z=D['Z']
STEM=dict(zip('甲乙丙丁戊己庚辛壬癸','未戌戌丑戌丑丑辰辰未'))
EX={
    '自坐':'壬寅辰未 壬申辰丑 己未辰 丁丑戌辰 庚寅丑未 庚申丑',
    '互坐':'丁丑辰戌 戊寅未辰 甲申丑未 庚寅未丑 戊申丑辰',
    '自乘':'壬申辰丑 壬寅辰未 己未辰辰 丙寅戌未 丙申戌丑 乙丑未 甲申未',
    '互乘':'戊寅未辰 戊申丑辰 辛未辰丑 甲申丑未 庚寅未丑 乙未辰未'
}


def rotate(c,d):
    return Z[(Z.index(c)+d)%12]


def tomb(c,fire):
    e=S['E'][c]
    return '戌' if fire and e=='土' else dict(zip('木火土金水','未戌辰丑辰'))[e]


def audit():
    models={'五行':{},'十干':{},'土从火':{},'寄支':{}}
    cards={}
    for k,xy,void in S['plates']():
        g,b=k[:2]
        a=D['H'][g]
        j=int(k[2:])-1
        uv=rotate(a,j)+rotate(b,j)
        inv=k[:2]+str((-j)%12+1)
        if L['tops'](inv)!=uv:
            raise ValueError(k)
        cards[k]=dict(inv=inv,xy=xy,uv=uv,void=void)
        for name,m in models.items():
            f=name=='土从火'
            stem=STEM[g] if name=='十干' else tomb(a if name=='寄支' else g,f)
            mn=stem+tomb(b,f)
            for rule in EX:
                actual=uv if rule.endswith('坐') else xy
                if actual==(mn if rule.startswith('自') else mn[::-1]):
                    m.setdefault(rule,[]).append(k)
    examples={}
    for rule,labels in EX.items():
        for label in labels.split():
            field='uv' if rule.endswith('坐') else 'xy'
            k,=[k for k,r in cards.items() if k.startswith(label[:2]) and r[field].startswith(label[2:])]
            r=cards[k]
            xy=r['xy']
            examples[rule+label]=dict(key=k,**r,match=[n for n,m in models.items() if k in m[rule]],
                void_xy=''.join(str(int(u in r['void'])) for u in xy),
                generals={p:D['D']['A']['gods'](k,xy,p) for p in L['PROFILES']})
    for m in models.values():
        for kind in ('自','互'):
            if {cards[k]['inv'] for k in m[kind+'坐']}!=set(m[kind+'乘']):
                raise ValueError(kind)
    return dict(models=models,examples=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
