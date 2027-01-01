"""Bifa 85-86. Attribute structural variation to the branch table or noble rule."""
from pathlib import Path
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('qiu-chou-3077-r1.py')))
L=A['L']
G=A['G']
GEN=A['ELEMENT']
C=A['OVER']
TESTS={'甲5':'戌','壬6':'午','乙8':'寅','癸6':'卯'}


def check(k,s,profile):
    seats=''.join(L['MOVE'](v,int(k[2:])-1) for v in s)
    gs=A['gods'](k,s,profile)
    events=[]
    for gen in gs:
        inner=''.join(str(int(C[G[u]]==GEN[w])) for u,w in zip(s,gen))
        clamp=''.join(str(int(C[G[b]]==G[u] and C[GEN[w]]==G[u])) for b,u,w in zip(seats,s,gen))
        events.append(dict(generals=gen,inner=inner,clamp=clamp))
    return dict(word=s,seats=seats,events=events)


def audit():
    result={}
    for n,t in L['X']['tables']().items():
        controls={}
        for k,s in t.items():
            short=k[0]+k[2:]
            if short in TESTS or k in ('甲辰12','甲申6'):
                controls[k]=check(k,s,'A') if L['X']['D']['kind'](s)=='三支' else dict(word=s)
        by_system={}
        for profile in L['PROFILES']:
            count=0
            triple=[]
            targeted=[]
            for k,s in t.items():
                if L['X']['D']['kind'](s)!='三支':
                    continue
                r=check(k,s,profile)
                for i,v in enumerate(r['events']):
                    label=k+'昼夜'[i]
                    count+=int(v['clamp'][0])
                    if v['clamp']=='111':
                        triple.append(label)
                    if v['inner'][0]=='1' and v['generals'][0]=='贵' and k[0]=='癸' and k[2:]=='6':
                        targeted.append(label)
            by_system[profile]=dict(first=count,triple=sorted(triple),gui=sorted(targeted))
        result[n]=dict(controls=controls,by_system=by_system)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
