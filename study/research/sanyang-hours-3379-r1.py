from pathlib import Path
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('pohua-example-3360-r1.py')))
Z=P['Z']
move=P['move']
tiger=P['tiger']
seat=P['seat']
take=P['take']
entries=P['entries']
gods=P['gods']
MONTHS=P['MONTHS']
PROFILES=P['PROFILES']

CASES={
    '甲戌5':['寅','午','白'],
    '壬戌2':['未','戌','白'],
    '癸巳4':['寅','戌辰','白蛇'],
    '癸丑4':['卯','巳戌','贵白'],
    '乙丑12':['酉','子寅卯辰','贵朱六勾']
}


def audit():
    out={}
    for p in PROFILES:
        rows={}
        for k,b,u,x,t in entries():
            if k not in CASES:
                continue
            h,w,target=CASES[k]
            a=gods(k,w,p)
            rows[k]=dict(h=h,j=P['jia'](k,h),word=w,target=target,actual=a,
                         noble=[take(k,p,i) for i in [0,1]],seq=gods(k,t['S'],p))
        windows={}
        counts=[]
        for n in range(13):
            fits=[]
            for s in Z:
                day=''.join(move(s,i) for i in range(n))
                missed=[k for k,v in rows.items() if v['actual'][int(v['h'] not in day)]!=v['target']]
                if not missed:
                    fits.append(s)
                if n==6:
                    windows[s]=missed
            counts.append(''.join(fits))
        out[p]=dict(rows=rows,six=windows,full=counts)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
