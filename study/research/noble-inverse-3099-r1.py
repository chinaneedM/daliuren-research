"""Infer each of 20 noble branches separately. No prescribed pairs or shared stems."""
import json
from itertools import combinations
from math import prod

Z='子丑寅卯辰巳午未申酉戌亥'
ST='甲乙丙丁戊己庚辛壬癸'
J='贵蛇朱六勾青空白常玄阴后'
# WYG volume 10 line, stem, time, sky branch, seat (or direction), general.
# For void constraints, the final two characters are allowed branches instead.
GROUPS={
    '96':'1116辛昼午未 1117甲夜午未 1117戊夜午未 1117庚夜午未 1121壬昼辰巳 1121癸昼辰巳 1125辛夜寅卯 1130甲昼子丑 1130戊昼子丑 1130庚昼子丑 1130乙昼子丑 1130己昼子丑',
    '91':'913己夜卯未白 913壬昼戌亥白 913壬夜戌亥白 913癸昼戌丑白 914甲昼申顺白 915戊夜寅顺白 917庚昼午逆白',
    '92':'948丙夜寅巳青 948丁夜寅未青 949戊昼申巳青 950己昼巳未青',
    '100':'1166丙昼亥巳贵 1170癸夜辰丑蛇 1171癸夜戌未白 1172癸昼戌丑白 1173癸昼辰未蛇',
    'inner':'782癸昼申巳六 783丁昼戌卯后 785癸夜卯申贵 786丙昼子辰蛇 787丁夜亥丑朱 788丁昼卯申勾 789壬夜申巳青 791丁昼午亥白 792丁昼卯酉常 794丁夜卯申空 795壬夜巳亥阴',
    'tiger':'173辛昼丑戌白 188乙昼未亥白 192丙昼辰子白 195丁夜辰亥白 198壬昼戌子白 198丁夜寅丑白 198壬夜申寅白 198癸夜申卯白 199壬昼子午白 199乙夜卯未白 199己夜卯未白 199丙昼午申白 200癸昼戌亥白 200癸夜戌亥白',
    'constant':'449乙昼申未常 450戊夜卯戌常 452戊夜卯子常 453壬昼丑子常 454辛夜午酉常 456壬夜未戌常 458癸夜未亥常 459癸夜未酉常 460辛昼寅未常',
    'other':'307甲夜寅酉白 467乙夜未酉蛇 570庚夜未申贵 146丙夜申巳蛇 147丁昼酉未朱',
    '53':'50丙昼戌巳蛇 50丙夜戌巳蛇'
}


def candidates(obs):
    s=obs.lstrip('0123456789')
    if len(s)==4:
        return s[2:]
    top,seat,general=s[2:]
    out=''
    for noble in Z:
        if seat in '顺逆':
            direct=seat
        else:
            ground=Z[(Z.index(noble)-Z.index(top)+Z.index(seat))%12]
            direct='顺' if ground in '亥子丑寅卯辰' else '逆'
        distance=(Z.index(top)-Z.index(noble))*(1 if direct=='顺' else -1)
        if J[distance%12]==general:
            out+=noble
    return out


def solve(data):
    result={g+h:Z for g in ST for h in '昼夜'}
    for obs in data:
        k=obs.lstrip('0123456789')[:2]
        result[k]=''.join(c for c in result[k] if c in data[obs])
    return dict(count=prod(map(len,result.values())),choices=result)


def audit():
    all_obs={}
    stages={}
    records={}
    for group,observations in GROUPS.items():
        records[group]={o:candidates(o) for o in observations.split()}
        all_obs.update(records[group])
        stages[group]=solve(all_obs)
    without={g:solve({k:v for k,v in all_obs.items() if k not in rows})
             for g,rows in records.items()}
    singles={o:solve({k:v for k,v in all_obs.items() if k!=o})['count'] for o in all_obs}
    critical={k:v for k,v in singles.items() if v!=1}
    minimum={}
    for slot in stages['53']['choices']:
        keys=[k for k in all_obs if k.lstrip('0123456789')[:2]==slot]
        for size in range(1,len(keys)+1):
            good=[c for c in combinations(keys,size)
                  if len(set.intersection(*(set(all_obs[k]) for k in c)))==1]
            if good:
                minimum[slot]=[list(c) for c in good]
                break
    return dict(records=records,stages=stages,without=without,critical=critical,minimum=minimum)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
