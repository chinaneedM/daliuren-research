"""Bifa 19. Explain the listed placements, not the divinatory outcome."""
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

EX='壬辰亥 癸巳丑 庚戌申 辛亥戌 戊午巳 己未未 甲戌巳 乙亥午'.split()
PAIRS=set(EX+[a+b for a in ['丙辰','丁巳'] for b in '辰戌丑未'])


GROUP=PAIRS|{'甲戌午','乙亥巳'}


def audit():
    out={}
    for earth in '子午':
        rows={}
        for k,xy,v in S['plates']():
            a=tai(k[0],earth)
            if '1' not in E['flags'](k,a)['mask'] and '3' not in E['flags'](k,a)['mask']:
                continue
            g=k[0]
            s=S['shift'](a,int(k[2:])-1)
            f=r(g,a)=='克'
            c=r(s,a)=='克'
            same=(xy[0]==a)
            rows[k]=dict(tai=a,seat=s,wealth=f,attack=c,atStem=same,
                paired=earth=='子' and k[:2]+s in PAIRS,
                grouped=earth=='子' and k[:2]+s in GROUP,mask=E['flags'](k,a)['mask'],
                wide=f or c,local=(f and same) or c,byRole=same if f else c)
        out[earth]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
