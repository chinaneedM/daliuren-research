
"""Compare two schematic allocations. No calendar dates are inferred."""
import json
from collections import Counter

BRANCHES='寅卯辰巳午未申酉戌亥子丑'
STEMS='甲乙丙丁戊己庚辛壬癸'
DETAIL=[
    '土5 丙5 甲20','甲7 乙23','乙7 壬5 戊18',
    '戊7 庚5 丙18','丙7 丁23','丁7 甲5 己18',
    '土5 壬5 庚20','庚7 辛23','辛7 丙5 戊18',
    '戊5 甲5 壬20','壬7 癸23','癸7 庚5 己18']


def audit():
    rows={}
    total=Counter()
    other=Counter()
    for i,(z,row) in enumerate(zip(BRANCHES,DETAIL)):
        season='木火金水'[i//3]
        coarse=season*(12 if i%3==2 else 30)+('土'*18 if i%3==2 else '')
        parts=[['木火土金水'[STEMS.index(s[0])//2] if s[0] in STEMS else '土',int(s[1:])]
               for s in row.split()]
        fine=''.join(a*n for a,n in parts)
        assert len(fine)==len(coarse)==30
        total.update(coarse)
        other.update(fine)
        rows[z]=dict(season=season,source=row,parts=parts,coarse=dict(Counter(coarse)),
            fine=dict(Counter(fine)),overlap=sum((Counter(coarse)&Counter(fine)).values()),
            aligned=sum(x==y for x,y in zip(coarse,fine)))
    return dict(rows=rows,coarse=dict(total),fine=dict(other))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
