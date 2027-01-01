
from datetime import date,timedelta
from pathlib import Path
import runpy
import json

P=runpy.run_path(str(Path(__file__).with_name('guimu-datong-3406-r1.py')))
cycle=P['cycle']
FIRST={1548:'戊申',1560:'戊戌',1572:'戊午',1584:'己酉',1596:'己亥'}
REFS=["https://www.shidianguji.com/book/LS0026/chapter/1k6tohtlnoylu","https://www.shidianguji.com/book/LS0026/chapter/1k6tokb80j85l","https://upload.wikimedia.org/wikipedia/commons/9/9d/NLC892-CBM0108-366548_%E5%A4%A7%E6%98%8E%E7%A9%86%E5%AE%97%E8%8E%8A%E7%9A%87%E5%B8%9D%E5%AF%A6%E9%8C%84_%E4%B8%83%E5%8D%81%E5%8D%B7_%E7%AC%AC11%E5%86%8A.pdf#page=2","https://www.shidianguji.com/zh/book/LS0026/chapter/1k6q5degujodu","https://www.shidianguji.com/zh/book/LS0026/chapter/1k6q5g05cwb2y"]


def audit():
    rows={}
    pool=P['audit']()
    for (y,first),url in zip(FIRST.items(),REFS):
        a=pool[str(y)]
        assert a['models']['datong']['both']=='full'
        index=next(i for i in range(60) if cycle(i)==first)
        n=(58-index)%60
        assert 0<=n<30
        dt=date.fromisoformat(a['date'])
        start=dt-timedelta(days=n)
        assert cycle((start-date(2000,1,7)).days)==first
        nj=date.fromisoformat(a['lunar']['first'])
        length=(nj-start).days
        assert length in (0,29,30)
        rows[str(y)]=dict(source=url,first=first,start=str(start),dt=str(dt),day=n+1,
                          lunarMonth=12 if length else 1,daysToNewYear=length)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
