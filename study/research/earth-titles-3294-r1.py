"""Heading and body tags are separate. Only the 39 S earth keys are sampled."""
from collections import Counter
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


D=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
EARTH=set('丑辰未戌')


def earth(w):
    return known(w) and set(w)<=EARTH


# Heading line of the day/key. The original-language list is two lines later.
TAGS={
    '乙丑1':(325,'稼'),
    '乙丑4':(381,'稼游'),
    '乙丑7':(435,'稼'),
    '乙丑10':(491,''),
    '辛未1':(1715,'稼游'),
    '癸酉1':(2153,'稼'),
    '癸酉10':(2339,'稼'),
    '乙亥4':(2695,'稼'),
    '乙亥10':(2770,'稼游'),
    '丁丑1':(2980,'稼游'),
    '癸未1':(4410,''),
    '癸未4':(4474,'稼游'),
    '癸未7':(4533,'稼游'),
    '癸未10':(4587,'稼'),
    '乙酉4':(4920,'稼'),
    '乙酉10':(5032,'稼'),
    '己丑1':(5787,'稼'),
    '壬辰10':(6517,'稼'),
    '癸巳1':(6574,'稼'),
    '癸巳4':(6630,'稼'),
    '乙未1':(7018,'稼游'),
    '乙未4':(7072,'稼游'),
    '乙未7':(7128,'稼'),
    '乙未10':(7184,'稼'),
    '辛丑1':(8302,'稼'),
    '癸卯1':(8703,'稼'),
    '癸卯4':(8768,'稼'),
    '乙巳4':(9271,'稼游'),
    '乙巳10':(9381,'稼游'),
    '丁未1':(9659,'稼'),
    '癸丑1':(10748,'稼游'),
    '癸丑4':(10793,'稼游'),
    '癸丑7':(10838,'稼游'),
    '癸丑10':(10877,'稼游'),
    '乙卯4':(11136,'稼'),
    '己未1':(12044,'稼'),
    '壬戌10':(12904,'稼'),
    '癸亥1':(12965,'稼'),
    '癸亥10':(13139,'稼'),
}
EXTRA={'乙亥4':2699,'癸未10':4600}


def audit():
    rows={}
    counts=Counter()
    for k,b,u,x,t in entries():
        w=t['S']
        if not earth(w):
            continue
        line,tag=TAGS[k]
        ding=D['ding'](k)
        counts[tag or '未列']+=1
        counts[('列游' if '游' in tag else '未列游')+('有丁' if ding in w else '无丁')]+=1
        rows[k]=dict(title=line,listLine=line+2,tags=tag,explicitTravelInBody=EXTRA.get(k),
                     up=u,w=w,ding=ding,dingIn=ding in w,dingFirst=ding==w[0],
                     months=[m for m in range(1,13) if D['horse'](m) in w])
    assert set(rows)==set(TAGS)
    return dict(counts=dict(counts),rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
