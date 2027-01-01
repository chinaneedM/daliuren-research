from pathlib import Path
import json
import runpy

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
Z=C['Z']
cycle=C['cycle']


def candidates(current,mode):
    out=[]
    for age in range(1,61):
        b=(current-age+1)%60
        if cycle(b)[1]!='申':
            continue
        for side,start,sign in [('男',2,1),('女',8,-1)]:
            offset=0 if mode=='fixed' else -2*(b//10)
            z=Z[(start+offset+sign*(age-1))%12]
            a=0 if mode=='fixed' else Z.index(cycle(b-b%10)[1])
            walk=Z[(a+(2 if side=='男' else -4))%12]
            for _ in range(age-1):
                walk=Z[(Z.index(walk)+sign)%12]
            assert walk==z
            if z=='丑':
                out.append([cycle(b),side,age])
    return out


def audit():
    return {cycle(n):{mode:candidates(n,mode) for mode in ['fixed','xun']} for n in range(60)}


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
