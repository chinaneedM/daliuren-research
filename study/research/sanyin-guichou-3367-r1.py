from pathlib import Path
import json
import runpy

D=runpy.run_path(str(Path(__file__).with_name('soul-headings-3364-r1.py')))
P=D['P']
Z=D['Z']
r=P['r']
gods=P['gods']
seat=P['seat']
entries=P['entries']
PH=P['PH']
HOME=P['HOME']
config=D['config']


def state(w,month):
    e='木火土金水'
    start=e.index('木火金水'[(month-1)//3])
    return ''.join('旺相死囚休'[(e.index(PH[z])-start)%5] for z in w)


def years(h):
    return ''.join(z for z in Z if r(h,z)=='克')


def clash(a,g):
    return '克' in (r(a,HOME[g]),r(HOME[g],a))


def tests(k,x,w,c):
    i=c['i']
    top=gods(k,x,c['p'])[i]
    gs=gods(k,w,c['p'])[i]
    sw=state(w,c['m'])
    back=all(a in '白常玄阴后' for a in top)
    main=c['rev'] and back and sw[0] in '死囚' and gs[0] in '玄白'
    return dict(top=top,seq=gs,states=sw,back=back,years=years(c['h']),
                main=main,both=main and sw[2] in '死囚',opposed=clash(w[0],gs[0]))


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if not k.startswith('癸丑'):
            continue
        cases={}
        for j,h in [('子','卯'),('亥','卯'),('亥','寅')]:
            if P['jia'](k,h)!=j:
                continue
            for p in 'ABC':
                c=config(k,1,p,j)
                c['p']=p
                c.update(tests(k,x,t['S'],c))
                c.update(yearTop=P['jia'](k,'丑'),lifeTop=P['jia'](k,'申'),
                         yearOK='丑' in c['years'],lifeOK='申' in c['years'])
                cases[j+h+p]=c
        if cases:
            rows[k]=dict(base=b,up=u,tables=t,cases=cases)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
