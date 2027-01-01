"""Vol. 8, local expressions only. Do not treat titles as observations."""
import json
Z='子丑寅卯辰巳午未申酉戌亥'
DIRECT=[
 ('盈阳',765,'卯巳','未'),('变盈',768,'','未酉'),('溟濛',776,'卯','亥丑'),
 ('冥阴',781,'','子戌'),('偃蹇',783,'','申'),('悖戾',786,'','午申戌'),
 ('凝阳',789,'辰','申午'),('励明',805,'巳',''),('回明',808,'巳卯','未'),
 ('转悖',811,'巳卯','丑'),('断涧',814,'卯','丑亥')]


def audit():
    labels=[dict(title=t,line=i,x=x,positive=on) for t,i,a,b in DIRECT
            for on,s in [(True,a),(False,b)] for x in s]
    def conflicts(group):
        return [i for i,v in enumerate(labels) if (v['x'] in group)!=v['positive']]
    def record(group):
        bad=conflicts(group)
        return dict(light=group,bad=bad,branches=''.join(x for x in Z if any(labels[i]['x']==x for i in bad)))
    free=[''.join(x for i,x in enumerate(Z) if mask>>i&1) for mask in range(4096)]
    exact=[w for w in free if not conflicts(w)]
    windows={(Z*2)[i:i+6]:len(conflicts((Z*2)[i:i+6])) for i in range(12)}
    return dict(labels=labels,models={k:record(v) for k,v in
                [('昼候选','卯辰巳午未申'),('半周',Z[:6]),('奇偶',Z[::2])]},
                exact=exact,six=windows,
                without_unseen=[w for w in free if all((v['x'] in w)==v['positive'] for v in labels
                    if v['title'] not in ('偃蹇','凝阳','涉疑','出三天','入三渊'))])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
