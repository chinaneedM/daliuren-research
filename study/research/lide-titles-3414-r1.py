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



from collections import Counter



def side(gs,sky='B'):
    return ''.join('N' if g=='贵' else sky if g=='空' else 'F' if g in '蛇朱六勾青' else 'B' for g in gs)


def noble(k,i,p='A'):
    return Z[gods(k,Z,p)[i].index('贵')]


def state(k,u,i,p='A'):
    z=noble(k,i,p)
    y=seat(k,z)
    gs=gods(k,u,p)[i]
    return dict(noble=z,on=y,door=y in '卯酉',generals=gs,six=side(gs),five=side(gs,'N'))


TITLES={"甲子3":143,"甲子9":252,"乙丑2":345,"乙丑4":383,"乙丑8":456,"丙寅1":549,"丙寅11":740,"丁卯11":1012,"戊辰9":1233,"己巳4":1389,"己巳8":1466,"己巳10":1499,"庚午9":1650,"辛未8":1833,"辛未10":1867,"壬申5":1983,"壬申7":2024,"癸酉1":2155,"癸酉7":2286,"甲戌3":2451,"甲戌9":2584,"乙亥2":2677,"乙亥4":2697,"乙亥8":2747,"丙子11":2953,"戊寅3":3220,"戊寅9":3346,"己卯2":3449,"己卯4":3491,"己卯8":3571,"庚辰9":3853,"辛巳2":3951,"辛巳8":4081,"壬午5":4252,"壬午7":4290,"壬午11":4366,"癸未5":4494,"癸未6":4517,"癸未11":4608,"甲申3":4682,"甲申9":4794,"戊子3":5612,"己丑2":5803,"己丑8":5893,"己丑10":5923,"庚寅3":5998,"庚寅9":6087,"辛卯2":6162,"辛卯4":6192,"辛卯8":6259,"辛卯10":6297,"壬辰5":6426,"壬辰7":6464,"癸巳1":6576,"癸巳7":6689,"癸巳11":6765,"甲午3":6840,"甲午9":6948,"乙未2":7038,"乙未4":7074,"乙未8":7149,"丙申1":7240,"丁酉1":7457,"丁酉7":7566,"戊戌3":7723,"戊戌9":7833,"己亥2":7925,"己亥4":7965,"己亥8":8047,"己亥10":8084,"庚子3":8156,"庚子9":8244,"辛丑2":8319,"辛丑8":8406,"壬寅1":8481,"壬寅5":8541,"壬寅7":8571,"癸卯1":8705,"癸卯5":8789,"癸卯7":8831,"癸卯11":8911,"甲辰3":8995,"甲辰9":9124,"乙巳8":9346,"丙午1":9438,"丁未7":9774,"戊申3":9915,"戊申9":9989,"己酉2":10060,"庚戌3":10245,"庚戌9":10331,"辛亥4":10441,"辛亥8":10508,"辛亥10":10537,"壬子1":10581,"壬子5":10636,"壬子7":10670,"壬子11":10725,"癸丑1":10750,"癸丑5":10810,"癸丑7":10840,"癸丑11":10893,"甲寅3":10948,"甲寅9":11035,"乙卯4":11138,"乙卯8":11197,"乙卯10":11226,"丙辰1":11270,"丙辰5":11327,"丙辰7":11364,"丙辰11":11452,"丁巳1":11498,"丁巳5":11586,"丁巳7":11632,"丁巳11":11724,"戊午3":11816,"戊午9":11954,"己未4":12110,"己未8":12185,"己未10":12223,"庚申3":12317,"庚申9":12430,"辛酉2":12525,"辛酉4":12563,"辛酉8":12639,"辛酉10":12677,"壬戌1":12734,"壬戌3":12774,"壬戌5":12811,"壬戌7":12849,"壬戌10":12906,"壬戌11":12925,"癸亥1":12967,"癸亥5":13047,"癸亥7":13084,"癸亥11":13160}


def explore(k,u,w):
    options={}
    for z in Z:
        y=seat(k,z)
        sign=1 if y in '亥子丑寅卯辰' else -1
        order='贵蛇朱六勾青空白常玄阴后'
        gs=''.join(order[sign*(Z.index(a)-Z.index(z))%12] for a in u+w)
        options[z]=dict(seat=y,door=y in '卯酉',generals=gs[:4],trans=gs[4:],code=side(gs[:4]))
    for i in range(2):
        assert options[noble(k,i)]['trans']==gods(k,w)[i]
    return options


def audit():
    rows={}
    stats={}
    anomalies={}
    for k,b,u,x,t in entries():
        pos=[state(k,u,i) for i in range(2)]
        doors=[i for i,a in enumerate(pos) if a['door']]
        for p in 'BC':
            assert sorted((state(k,u,i,p)['on'] for i in range(2)))==sorted(a['on'] for a in pos)
        n=len(doors)
        c=stats.setdefault(str(n),Counter())
        c['all']+=1
        c['title']+=int(k in TITLES)
        if not n and k in TITLES:
            anomalies[k]=dict(upper=u,triple=t['S'],options=explore(k,u,t['S']))
        if n or k in TITLES:
            rows[k]=dict(title=TITLES.get(k),on=''.join(a['on'] for a in pos),
                         day=0 in doors,night=1 in doors,types=[pos[i]['six'] for i in doors])
    return dict(stats=stats,rows=rows,anomalies=anomalies)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
