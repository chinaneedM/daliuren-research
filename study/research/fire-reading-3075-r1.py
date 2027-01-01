"""Bifa 84. Two readings of the self-punishment line, with other relations held fixed."""
from pathlib import Path
import json
import runpy

L=runpy.run_path(str(Path(__file__).with_name('harmony-general-3074-r1.py')))
Z=L['Z']


def predicates(xy,c,fire):
    p={'午':fire,'酉':'酉','子':'卯','卯':'子'}[c]
    h=Z[(7-Z.index(c))%12]
    o=L['MOVE'](c,6)
    return ''.join(tag for tag,v in zip('刑害冲',(p,h,o)) if v in xy)


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        data={}
        for k,s in t.items():
            g=L['group'](s)
            if not g:
                continue
            xy=L['tops'](k)
            data[k]=dict(tops=xy,word=s,**{x:predicates(xy,g[1],x) for x in '午子'})
        compare={}
        for g in L['GROUPS']:
            own=next(z for z in g if z in '辰午酉亥')
            a={k for k,v in data.items() if L['group'](v['word'])==g and own in v['tops']}
            b={k for k,v in data.items() if L['group'](v['word'])==g and '刑' in v['午']}
            compare[g]=dict(rule75=sorted(a),rule84=sorted(b),both=sorted(a&b))
        out[n]=dict(compare=compare,summary={x:dict(any=sum(bool(v[x]) for v in data.values()),
                                    punishment=sum('刑' in v[x] for v in data.values()),
                                    collision=sum('刑' in v[x] and '冲' in v[x] for v in data.values()),
                                    paired=sorted(k for k,v in data.items() if v[x] and
                                           L['markers'](v['tops'],v['word'])['center_pair']))
                            for x in '午子'},
                    changed={k:v for k,v in data.items() if v['午']!=v['子']})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
