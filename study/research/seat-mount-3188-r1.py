"""Bifa 19. Distinguish the general's phase, its upper branch and its seat."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']


def tai(a,earth='子'):
    return next(x for x in Z if S['stage'](a,x,{'子':'寅','午':'申'}[earth])=='胎')

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))


def audit():
    out={}
    for tag,base in [('六','卯'),('后','子')]:
        rows={}
        for k,xy,v in S['plates']():
            if k[0:2] not in '甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉'.split():
                continue
            for i,h in enumerate('昼夜'):
                z,d=T['mount'](k,i,'A',tag)
                q=S['shift'](z,int(k[2:])-1)
                m=lambda u:(Z.index(u)+6)%12+1
                rows[k[0]+k[2:]+h]=dict(z=z,q=q,d=d,A=m(z) if r(z,base)=='克' else 0,
                    B=m(q) if r(q,z)=='克' else 0,C=m(q) if r(q,base)=='克' else 0)
        out[tag]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
