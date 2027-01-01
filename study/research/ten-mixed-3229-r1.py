"""Ten mixed relations, eight carriers, two different tests of 初传."""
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


TEN=['寅生火','辰墓水','辰墓土','巳生金','申生土','未墓木','申生水','戌墓火','亥生木','丑墓金']
ST='甲乙丙丁戊己庚辛壬癸'


def audit():
    maps={c:[s[1:] for s in TEN if s[0]==c] for c in Z}
    out={}
    for n,t in L['X']['tables']().items():
        a={name:[] for name in ['全缺初','四仲','四孟','四季','本生','本墓','火土同生','火土同墓','戌加未']}
        for key,w in t.items():
            x=w[0]
            if x not in Z:
                a['全缺初'].append(key)
                continue
            e='木火土金水'[ST.index(key[0])//2]
            a[['四仲','四季','四孟'][Z.index(x)%3]].append(key)
            for p in ['生','墓']:
                if p+e in maps[x]:
                    a['本'+p].append(key)
                if p+('火' if e=='土' else e) in maps[x]:
                    a['火土同'+p].append(key)
            if x=='戌' and S['shift'](x,int(key[2:])-1)=='未':
                a['戌加未'].append(key)
        out[n]=dict(keys=a,colour=t['甲子4'])
    q=L['Q']['analyze']('甲子4')
    return dict(maps=maps,books=out,colour=q)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
