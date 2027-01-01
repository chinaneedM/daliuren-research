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

TITLE=runpy.run_path(str(Path(__file__).with_name('zhizhi-net-index-3355-r1.py')))['HITS']

SELF='辰午酉亥'
EXAMPLES={
    '壬辰':'亥辰戌','壬午':'亥午子','乙亥':'辰亥巳','乙酉':'辰酉卯',
    '丁卯':'卯子午','己卯':'卯子午','辛卯':'卯子午',
    '壬申':'亥申寅','壬戌':'亥戌未','壬子':'亥子卯','壬寅':'亥寅巳',
    '乙丑':'辰丑戌','乙未':'辰未丑','乙巳':'辰巳申','乙卯':'辰卯子',
    '丁酉':'酉未丑','己酉':'酉未丑','辛酉':'酉戌未',
    '丁亥':'亥未丑','己亥':'亥未丑','辛亥':'亥戌未'}


def audit():
    out={}
    for k,b,u,x,t in entries():
        if k[2:]!='1':
            continue
        name=k[:2]
        w=t['S']
        out[k]=dict(base=b,up=u,title='杜传' in TITLE.get(k,''),example=EXAMPLES.get(name),
                    tables=t,initialSelf=w[0] in SELF,middleSelf=w[1] in SELF,
                    finalOpposite=w[-1]==move(w[1],6),firstCardinal=w[0] in M,
                    gang=seat(k,'辰'))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
