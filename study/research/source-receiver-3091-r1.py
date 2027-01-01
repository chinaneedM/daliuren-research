"""Bifa 93-94. What becomes of the unique feeding candidate on its seat?"""
from pathlib import Path
import runpy
import json

R=runpy.run_path(str(Path(__file__).with_name('fan-void-3084-r1.py')))
W=R['W']
L=W['L']
S=W['S']
LIST='甲辰5 甲戌11 戊辰7 戊戌7 丙子6 戊辰6 戊子4 庚辰6 丁亥5 壬戌8 甲申11 庚子3 乙卯9 乙卯3 庚寅3 甲申5'.split()


def audit():
    tables=L['X']['tables']()
    out={}
    for k,xy,void in S['plates']():
        r=L['Q']['analyze'](k)
        c=r['eligible']
        feed=[x for x in c if S['feeds'](x,k[0])]
        if len(c)<2 or not feed:
            continue
        b,=feed
        rank=r['parity_first']
        u=r['ground'][b]
        if W['MOVE'](u,r['delta'])!=b:
            raise ValueError(k)
        picks={n:t[k] for n,t in tables.items()}
        item=R['voids'](k,b)
        labels=[]
        if S['relations'](u,b)=='克':
            labels.append('座克')
        if S['stage'](b,u)=='生':
            labels.append('坐长生')
        if b in void:
            labels.append('旬空')
        if u in void:
            labels.append('座空')
        out[k]=dict(pool=c,feed=b,seat=u,rank=rank,depth=r['depth_after_parity'],
            mask=item['mask'],labels=labels,readings=picks,layer=r['layer'],
            selected=len(rank)!=1 or S['relations'](rank,k[0]) not in ('生','同'))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
