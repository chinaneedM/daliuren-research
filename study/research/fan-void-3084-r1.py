"""Bifa 90. Opposite pairs and direct vs seated voids. Preserve broken readings."""
from pathlib import Path
from collections import Counter
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
W=P['W']
L=W['L']
F=P['F']
NAMED='己酉 乙丑 戊辰 戊寅 戊午 戊戌 戊申 戊子 己亥 庚戌 甲辰'.split()


def voids(k,s):
    start=W['MOVE'](k[1],-F['G'].index(k[0]))
    void=W['MOVE'](start,-2)+W['MOVE'](start,-1)
    seats=''.join(W['MOVE'](x,int(k[2:])-1) for x in s)
    mask=''.join('1' if x in void else '2' if y in void else '0' for x,y in zip(s,seats))
    return dict(word=s,void=void,seats=seats,mask=mask)


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        missing={}
        full={}
        other={}
        masks=Counter()
        for day in F['DAYS']:
            k=day+'7'
            s=t[k]
            if L['X']['D']['kind'](s)!='三支':
                missing[day]=s
                continue
            r=voids(k,s)
            masks[r['mask']]+=1
            if '0' not in r['mask']:
                full[day]=r
            if s[1]!=F['opposite'](s[0]) or s[2]!=s[0]:
                other[day]=r
            else:
                # Check via the literal two adjacent voids of each ten-day block.
                gap='戌亥 申酉 午未 辰巳 寅卯 子丑'.split()[F['DAYS'].index(day)//10]
                expect='121' if s[0] in gap else '212' if s[1] in gap else '000'
                if r['mask']!=expect:
                    raise ValueError((k,s))
        out[n]=dict(masks=dict(masks),full=full,other=other,missing=missing,
                    extra=sorted(set(full)-set(NAMED)))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
