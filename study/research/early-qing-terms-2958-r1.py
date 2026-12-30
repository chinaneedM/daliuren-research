"""Compare the local labels of an event. Never impute a missing capital label."""
from pathlib import Path
import runpy
import json

HERE=Path(__file__).resolve().parent
A=runpy.run_path(str(HERE/'provincial-terms-2946-r1.py'))
D=json.loads((HERE.parent/'data/early-qing-terms-2958-r1.json').read_text(encoding='utf-8'))
TERMS=('冬至','大寒')


def printed(year, term, *, blank_zero=False):
    cells=D['books'][year][term]
    return {p:A['clock'](v,blank_zero=blank_zero) if v else None
            for p,v in zip(D['columns'],cells,strict=True)}


def offsets(values, anchor):
    if values[anchor] is None:
        raise ValueError('missing reference')
    return {p:v-values[anchor] for p,v in values.items() if v is not None and p!=anchor}


def mei():
    return {p:s*(15*k+f) for p,(s,k,f) in D['mei']['offsets'].items()}


def residuals(year, term, anchor='山东'):
    chart=offsets(printed(year,term),anchor)
    reference=offsets(dict(mei(),顺天府=0),anchor)
    return {p:v-reference[p] for p,v in chart.items()}


def branch(value):
    # Local label only, no decision on the day boundary.
    return A['Z'][((value+60)//120)%12]


if __name__=='__main__':
    print('梅表',mei())
    for year in D['books']:
        for term in TERMS:
            v=printed(year,term)
            print(year,term,'相对山东',offsets(v,'山东'),'相对梅表残差',residuals(year,term))
    v=printed('康熙十八','冬至')
    for p in ('盛京','朝鲜'):
        adjusted=v['顺天府']+mei()[p]
        print(p,'年本',v[p],branch(v[p]),'试套梅表',adjusted,branch(adjusted))
