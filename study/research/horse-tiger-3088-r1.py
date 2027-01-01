"""Bifa 91. Horse, ghost and tiger are separate filters before empty status."""
from pathlib import Path
import runpy
import json

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))
W=T['W']
P=T['R']['P']
L=T['L']
EX='戊辰6 戊辰8 戊辰10 戊子6 甲寅11 甲寅1 甲寅3 甲午11'.split()
CTRL='戊寅10 甲子3 甲子11'.split()


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,h,xy,b,d in T['cases']('A'):
            if P['post'](k[1])!=b and k not in CTRL and not (k[0]=='甲' and k[2:]=='11'):
                continue
            s=t[k]
            seat=W['MOVE'](b,int(k[2:])-1)
            inverse=W['MOVE'](b,1-int(k[2:]))
            void=T['R']['voids'](k,b)
            if L['X']['D']['kind'](s)=='三支' and b in xy+s:
                positions=P['positions'](xy+s,b)
            elif L['X']['D']['kind'](s)=='三支':
                positions='无'
            else:
                positions='缺' if b not in xy else P['positions'](xy,b)+'缺'
            rows[k+h]=dict(tiger=b,seat=seat,shadow=inverse,word=s,pos=positions,
                           empty=void['mask'],post=P['post'](k[1])==b)
        out[n]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
