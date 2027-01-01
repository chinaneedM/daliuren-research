"""Bifa 41. Test the named lu and branch post horse, and swapped positions."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

M=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))


def audit():
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        lu=M['LU'][g]
        horse=M['P']['post'](b)
        if xy in (lu+horse,horse+lu):
            out[k]=dict(xy=xy,horse=horse,lu=lu,cross=xy==horse+lu,straight=xy==lu+horse,
                        mask=E['flags'](k,xy)['mask'],gods=E['T']['D']['A']['gods'](k,xy))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
