"""Bifa 53. Infer each double mount from the seated general and its home."""
from pathlib import Path
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
Z=A['S']['Z']
S=A['S']
T=A['T']
# Compare volume 2 (Tianhou at Zi) and the assignment implied by the Ren example.
HOMES=dict(zip('丑巳午卯辰寅戌申未子酉亥','贵蛇朱六勾青空白常玄阴后'))
CITED='丙戌巳 己辰未 己辰辰 壬辰亥 辛丑申 甲未丑 甲未戌 乙未巳 壬辰巳 癸辰巳 庚丑丑 庚丑戌 丁戌巳'.split()


def audit():
    all_hits={}
    book2={**HOMES,'亥':'玄','子':'后'}
    alternative={}
    for g in S['ST']:
        sample=next(k for k,xy,v in S['plates']() if k[0]==g)
        grave=next(z for z in Z if S['stage'](g,z)=='墓')
        for base in Z:
            j=(Z.index(base)-Z.index(grave))%12+1
            k=sample[:2]+str(j)
            upper=T['D']['A']['gods'](k,grave)
            when=''.join(h for h,c in zip('昼夜',upper) if c==HOMES[base])
            key=g+grave+base
            other=''.join(h for h,c in zip('昼夜',upper) if c==book2[base])
            if other or key in CITED:
                alternative[key]=dict(hours=other,general=book2[base],upper=upper)
            if when or key in CITED:
                all_hits[key]=dict(j=j,general=HOMES[base],upper=upper,hours=when,listed=key in CITED)
    bing={}
    t=A['L']['X']['tables']()
    for k,xy,v in S['plates']():
        if k[0]=='丙' and k[2:]=='8':
            bing[k]=dict(xy=xy,void=v,dragon=T['D']['A']['gods'](k,'辰'),
                         towers={n:table[k] for n,table in t.items()})
    return dict(hits=all_hits,bing=bing,book2=alternative)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
