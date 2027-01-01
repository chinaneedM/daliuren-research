"""Manual metadata only. Original course field on the reading site before the verse."""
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


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

OBS={
    '甲子4':(161,'三交 高盖 天烦 三奇'),
    '丁卯1':(784,'三交'),
    '丁卯4':(852,'三交 二烦'),
    '丁卯7':(921,'三交 二烦'),
    '丁卯10':(989,'三交 地烦 六仪'),
    '庚午10':(1669,'三交 高盖 二烦'),
    '癸酉4':(2218,'三交 轩盖 二烦'),
    '癸酉7':(2286,'三交'),
    '丙子4':(2848,'三交 轩盖 二烦'),
    '丙子7':(2893,'三交'),
    '己卯1':(3426,'三交'),
    '己卯4':(3491,'三交 二烦'),
    '己卯7':(3548,'三交'),
    '己卯10':(3613,'三交'),
    '壬午7':(4290,'三交'),
    '壬午10':(4347,'三交 二烦'),
    '乙酉7':(4977,''),
    '戊子7':(5688,'高盖'),
    '戊子10':(5745,'三交'),
    '辛卯1':(6147,'三交'),
    '辛卯7':(6237,''),
    '辛卯10':(6297,'天烦'),
    '丁酉4':(7511,'三交 轩盖'),
    '丁酉7':(7566,''),
    '丁酉10':(7625,'高盖'),
    '庚子4':(8170,'高盖 六仪'),
    '庚子10':(8259,'三交 六仪'),
    '癸卯7':(8831,''),
    '癸卯10':(8888,'三交'),
    '丙午4':(9493,'三交'),
    '丙午7':(9549,'三交'),
    '己酉4':(10090,'高盖'),
    '己酉7':(10135,''),
    '己酉10':(10175,'三交'),
    '壬子4':(10625,'三交 高盖'),
    '壬子7':(10670,''),
    '壬子10':(10715,'三交'),
    '乙卯7':(11183,'三交'),
    '乙卯10':(11226,'三交'),
    '戊午7':(11908,'三交'),
    '戊午10':(11977,'三交'),
    '辛酉4':(12563,'三交 高盖'),
    '辛酉7':(12620,''),
    '辛酉10':(12677,'三交'),
}


def audit():
    byCourse={}
    rows={}
    byTitle={}
    for k,b,u,x,t in entries():
        w=t['S']
        if not middle(w) or k[1] not in M:
            continue
        line,names=OBS[k]
        names=names.split()
        for name in names:
            byTitle.setdefault(name,[]).append(k)
        rows[k]=dict(line=line,tags=names,uppers=u,w=w,generals=list(gods(k,w)))
        for g in (k[2:],'午卯子' if w=='午卯子' else 'other','total'):
            c=byCourse.setdefault(g,Counter())
            c['n']+=1
            c['three']+=int('三交' in names)
            c['canopy']+=int('轩盖' in names or '高盖' in names)
            c['four']+=int(len(set(k[1]+w))==4)
            c['both']+=int('三交' in names and len(set(k[1]+w))==4)
    assert rows.keys()==OBS.keys()
    return dict(stats=byCourse,titles=byTitle,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
