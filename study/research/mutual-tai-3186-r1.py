"""Bifa 19. Four fixed earth conventions and a per-day set-valued alternative."""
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

LIST=set('戊寅酉 乙丑子 己未子 癸未子 己未午 癸丑午 己丑午 辛未午 丁丑午 甲申卯 庚寅酉'.split())


def audit():
    out={}
    for k,xy,v in S['plates']():
        a,b=k[:2]
        ok=[c+d for c in '子午' for d in '子午' if xy==tai(b,d)+tai(a,c)]
        listed=a+b+xy[0] in LIST
        if ok or listed:
            out[k]=dict(xy=xy,mask=ok,listed=listed,void=E['flags'](k,xy)['mask'],
                        same=xy[0]==xy[1],cross=(Z.index(b)+Z.index(xy[0]))%12==1 and xy[0]!=xy[1])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
