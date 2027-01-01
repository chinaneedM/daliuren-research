from pathlib import Path
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('pohua-example-3360-r1.py')))
Z=P['Z']
move=P['move']
tiger=P['tiger']
seat=P['seat']
take=P['take']
entries=P['entries']
gods=P['gods']
MONTHS=P['MONTHS']
PROFILES=P['PROFILES']

TABLE={
    '游魂':['亥子丑寅卯辰巳午未申酉戌',[200,201,216,230,245,260,274,289,304,318,333,347]],
    '丧魂':['未辰丑戌未辰丑戌未辰丑戌',[196,206,216,239,250,260,270,293,304,314,324,347]],
    '生气':['子丑寅卯辰巳午未申酉戌亥',[188,202,217,232,246,261,275,290,305,319,334,349]],
    '丧车':['酉酉酉子子子卯卯卯午午午',[198,211,225,228,242,255,272,286,299,316,329,343]],
    '天鬼':['酉午卯子酉午卯子酉午卯？',[198,208,218,228,252,262,272,282,306,316,326,336]],
    '伏殃':['申酉戌亥子丑寅卯辰巳午未',[197,211,226,241,242,256,271,286,300,315,329,344]]
}


def month(n):
    v={a:s[n-1] for a,(s,_) in TABLE.items()}
    v.update(飞魂=move('亥',n-1),丧魄=move('未',-3*(n-1)),课经伏殃=move('酉',-3*(n-1)),
             死神=MONTHS[n-1][0][0],死气=MONTHS[n-1][0][1])
    return v


def audit():
    rows=[month(n) for n in range(1,13)]
    comp={}
    for a,b in [('游魂','飞魂'),('丧魂','丧魄'),('丧车','丧魂'),('天鬼','课经伏殃'),('伏殃','课经伏殃')]:
        comp[a+b]=[i for i,v in enumerate(rows,1) if v[a]==v[b]]
    for i,v in enumerate(rows):
        assert v['丧车']==move('酉',3*(i//3))
        assert v['伏殃']==move('申',i)
        assert v['生气']==move(v['飞魂'],1)==move(v['死气'],6)
        assert v['死神']==move(v['飞魂'],6)
        assert v['丧魄']==move(v['课经伏殃'],-2)
    return dict(source=TABLE,months=rows,comp=comp,
                coincide=[n for n,v in enumerate(rows,1) if v['飞魂']==v['丧魄']])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
