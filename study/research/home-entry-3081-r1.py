"""Bifa 88. Relative position vs the source of generation or restraint."""
from pathlib import Path
import json
import runpy

T=runpy.run_path(str(Path(__file__).with_name('tomb-inverse-3080-r1.py')))
S=T['S']
H=T['D']['H']


def audit():
    result={}
    for k,xy,void in S['plates']():
        g,b=k[:2]
        a=H[g]
        # 天盘干寄支临地盘支；天盘日支临地盘干寄支
        tags=[tag for tag,ok in [('干加支',xy[1]==a),('支加干',xy[0]==b)] if ok]
        if not tags:
            continue
        d=1-int(k[2:])
        if (('干加支' in tags)!=(T['rotate'](a,-d)==b) or
                ('支加干' in tags)!=(T['rotate'](b,-d)==a)):
            raise ValueError(k)
        result[k]=dict(tags=tags,xy=xy,a=a,void=void,branch_to_stem=S['relations'](b,g),
                       branch_to_home=S['relations'](b,a),tomb=b==T['tomb'](g,False),
                       stem_tomb=b==T['STEM'][g],void_home=a in void)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
