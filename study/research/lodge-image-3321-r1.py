"""Compare the dated chart with variants of the traditional rule, not a modern ephemeris."""
import json
from itertools import combinations
DAYS={
    '午':[[14,15,16],[12,13,14],[9,10,11],[7,8,9],[5,6,7],[2,3,4],[1,2],[26,27,28],[25,26,27],[22,23,24],[19,20,21],[15,16,17]],
    '酉':[[6,7,8],[4,5,6],[1,2,3],[1],[29,30],[26,27,28],[23,24,25],[18,19,20],[26,27,28],[14,15,16],[11,12,13],[8,9,10]],
    '子':[[30],[28,29,30],[26,27,28],[24,25,26],[19,20,21],[23,24],[26,27,28],[11,12,13],[9,10],[6,7,8],[3,4,5],[1,2]],
    '卯':[[22,23,24],[21,22,23],[18,19,20,21],[16,17,18],[14,15,16,17],[11,12,13,14],[8,9,10,11],[3,4,5,6],[1,2,3,4],[1,30],[27,28,29],[24,25,26,27]],
}
LODGES='角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸'
PALACE='辰辰卯卯卯寅寅丑丑子子子亥亥戌戌酉酉酉申申未未午午午巳巳'
START='室奎胃毕参鬼张角氐心斗虚'
HOLD='奎井张翼氐斗'


def targets():
    return {(m,d,p) for p,months in DAYS.items() for m,days in enumerate(months,1) for d in days}


def predict(hold=HOLD,tenth='心'):
    rows={}
    for m,z in enumerate(START.replace('心',tenth),1):
        seq=''
        i=LODGES.index(z)
        while len(seq)<30:
            seq+=LODGES[i]*(1+(LODGES[i] in hold))
            i=(i+1)%28
        for d,z in enumerate(seq[:30],1):
            rows[m,d]=(z,PALACE[LODGES.index(z)])
    return rows


def stat(rows,table):
    calc={(m,d,p) for (m,d),(s,p) in rows.items() if p in DAYS}
    return [len(calc&table),len(table-calc),len(calc-table)]


def audit():
    table=targets()
    old=table|{(6,25,'子')}
    q=predict()
    model={}
    for i in range(7):
        for h in combinations(HOLD,i):
            for tenth in '心尾':
                r=predict(h,tenth)
                model[''.join(h)+'/'+tenth]=[stat(r,table),stat(r,old)]
    seen={}
    for m,d,p in sorted(table):
        seen.setdefault(f'{m}-{d}',[]).append(p)
    obs={f'{m}-{d}':dict(lodge=z,palace=p,listed=seen.get(f'{m}-{d}',[])) for (m,d),(z,p) in q.items()}
    return dict(n=len(table),dates=len(seen),double={k:v for k,v in seen.items() if len(v)>1},
                variants=model,baseline=obs)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
