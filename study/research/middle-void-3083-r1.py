"""Bifa 89. Test the eight named middle void days without imputing a ninth."""
from pathlib import Path
from collections import Counter
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
F=P['F']
W=P['W']
NAMED='癸酉 己未 丙子 戊寅 辛巳 丁亥 甲午 庚戌'.split()


def sources():
    data=json.loads((F['ROOT']/'SESSION-2524-JINGWEI-EXPLICIT-FUYIN-FANYIN-RULE-CROSSCHECK-R1.json').read_text(encoding='utf-8'))
    t={'group':F['attestations'](),'jingwei':{r['day']:r['table'] for r in data['fuyin_rows']}}
    for name,book in W['L']['X']['tables']().items():
        t[name]={d:book[d+'1'] for d in F['DAYS']}
    return t


def audit():
    result={}
    for name,t in sources().items():
        masks=Counter()
        middle={}
        variants={}
        ding={}
        for i,day in enumerate(F['DAYS']):
            s=t[day]
            void='戌亥 申酉 午未 辰巳 寅卯 子丑'.split()[i//10]
            if W['L']['X']['D']['kind'](s)!='三支':
                raise ValueError((day,s))
            mask=''.join(str(int(x in void)) for x in s)
            masks[mask]+=1
            base,_,action=F['run'](day)
            if s!=base:
                variants[day]=dict(s=s,base=base,void=void,mask=mask)
            if mask[1]=='1':
                middle[day]=dict(s=s,void=void,mask=mask,step=action,edge=F['X'][s[1]]==s[2])
            if P['ding'](day) in s:
                ding[day]=s
        result[name]=dict(masks=dict(masks),middle=middle,variants=variants,ding=ding)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
