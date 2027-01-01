"""Bifa 38. Compare individual day/night assertions, not only totals."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

# Jicheng 480/55. Expand paired branches. 己亥加戌 read as 巳亥加戌.
LIST={
    '甲子':'辰戌 辰戌','戊辰':'戌辰 戌辰','乙丑':'卯 亥','庚午':'戌辰 戌辰',
    '己巳':'卯 亥','丙寅':'申寅 子','丁卯':'- 子午',
    '甲申':'辰戌 辰戌','戊子':'辰戌 辰戌','庚寅':'辰戌 辰戌','乙酉':'卯酉 亥巳',
    '丙戌':'申寅 子午','丁亥':'申寅 午子','壬辰':'申寅 子午',
    '甲戌':'戌辰 戌辰','戊寅':'戌辰 戌辰','庚辰':'戌辰 戌辰',
    '乙亥':'卯酉 巳亥','己卯':'卯酉 巳亥'
}


def audit():
    names={day+h:''.join(sorted(w,key=Z.index)) for day,raw in LIST.items()
           for h,w in zip('昼夜',raw.split()) if w!='-'}
    allowed={}
    for tag,w in names.items():
        key=tag[0]+tag[-1]
        allowed.setdefault(key,set(Z))
        for x in w:
            allowed[key]&={S['shift'](x,3),S['shift'](x,-3)}
    result={}
    for p in E['L']['PROFILES']:
        projection={}
        for k,xy,v in S['plates']():
            head=S['shift'](k[1],-S['ST'].index(k[0]))
            for i,h in enumerate('昼夜'):
                x,sign=E['T']['mount'](k,i,p,'玄')
                if S['shift'](x,int(k[2:])-1)==head:
                    projection.setdefault(k[:2]+h,[]).append(x)
        pool={tag:''.join(sorted(w,key=Z.index)) for tag,w in projection.items()}
        errors={tag:''.join(x for x in w if x not in pool.get(tag,'')) for tag,w in names.items()}
        missing={tag:''.join(x for x in w if x not in names.get(tag,'')) for tag,w in pool.items()}
        result[p]=dict(pool=pool,errors={k:v for k,v in errors.items() if v},
                       unlisted={k:v for k,v in missing.items() if v})
    choices={}
    for g,pair in zip(S['ST'],L['PROFILES']['A'].split()):
        choices[g]=[w for w in (pair,pair[::-1])
                    if all(a in allowed.get(g+h,Z) for a,h in zip(w,'昼夜'))]
    return dict(choices=choices,text=names,allowed={k:''.join(sorted(v,key=Z.index)) for k,v in allowed.items()},
                profiles=result)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
