"""Bifa 58. Check the first wealth and the actual chain on each chart."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
CASES='戊申11 丙寅10 丁卯11 癸未8 己酉7 己酉9 壬寅7 壬寅1'.split()


def audit():
    data=E['probe'](CASES)
    for k,v in data.items():
        for r in v['words'].values():
            if 'unknown' in r:
                continue
            r['first_grave']=[E['S']['stage'](r['word'][0],x)=='墓' for x in r['word'][1:]]
    return data


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
