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



def audit():
    out={}
    fits={'文':[],'图':[],'共':[]}
    for k,b,u,x,t in entries():
        if k[:2]!='庚子':
            continue
        d=(1-int(k[2:]))%12
        seats=''.join(move(a,-d) for a in '卯申')
        w=t['S']
        header=move('戌',d)=='亥'
        txt=seats=='寅未' and header
        pic=(u=='未午亥戌' and w=='戌酉申' and gods(k,u)[1]=='贵蛇常玄' and
             gods(k,w)[1]=='玄阴后' and move('巳',d)=='辰')
        for tag,flag in zip(fits,(txt,pic,txt and pic)):
            if flag:
                fits[tag].append(k)
        out[k]=dict(delta=d,upper=u,stemBranch=x,seats=seats,trans=t,
                    four=gods(k,u),three=gods(k,w),outer=''.join(move(a,d) for a in '巳午未申'),
                    hourIfHai=move('亥',-d),generalIfXu=move('戌',d),
                    seatToVirtue=r(seats[1],'申'),penaltyToVirtue=r('卯','申'))
    return dict(fits=fits,all=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
