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

PH=S['E']
BIRTH=dict(zip('木火土金水','亥寅申巳申'))
TOMB=dict(zip('木火土金水','未戌辰丑辰'))


def seat(k,z):
    return move(z,int(k[2:])-1)



def top(k,z):
    return move(z,1-int(k[2:]))



DOORS='卯酉'


def check(k,w):
    z=k[1]
    f=w[0]
    g=seat(k,f)
    return dict(day=z in DOORS,first=f in DOORS,below=g in DOORS,word=w,seat=g,
                anyDoor=any(a in DOORS for a in w),sameFirst=f==z,sameBelow=g==z)


def code(v):
    return ''.join(str(int(v[i])) for i in ['day','first','below'])

TITLES=dict([["丙寅3",586],["丁卯1",784],["丁卯11",1012],["丁卯12",1034],["庚午6",1614],["癸酉7",2286],["戊寅3",3220],["己卯3",3472],["乙酉7",4977],["戊子5",5650],["辛卯1",6147],["辛卯4",6192],["辛卯6",6222],["辛卯7",6237],["辛卯9",6278],["辛卯11",6316],["辛卯12",6335],["丁酉7",7566],["庚子10",8259],["癸卯7",8831],["癸卯12",8934],["己酉1",10045],["己酉7",10135],["乙卯7",11183],["庚申6",12373],["辛酉1",12506],["辛酉7",12620]])


def discriminant(k,w):
    z=E['flags'](k,w)['mask']
    day,night=gods(k,w)
    if k=='己卯3':
        return w[2]=='酉' and day[2]=='玄' and z[2]=='1'
    if k=='辛卯9':
        return w[1]=='亥' and day[1]=='青' and z[0]=='1'
    if k=='辛卯11':
        return r(w[0],k[0])=='克' and z[1:]=='12'
    if k=='丁卯11':
        return w[0]=='酉' and day[0]=='朱' and z[1:]=='12'
    return None


def audit():
    out={}
    for k,b,u,x,t in entries():
        if k not in TITLES:
            continue
        views={n:check(k,w) if known(w) else None for n,w in t.items()}
        diagnostics={w:[E['flags'](k,w)['mask'],gods(k,w)[0],discriminant(k,w)] for w in sorted(set(t.values())) if known(w)}
        out[k]=dict(diagnostics=diagnostics,line=TITLES[k],up=u,views=views,
                    codes={n:code(v) if v else None for n,v in views.items()})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
