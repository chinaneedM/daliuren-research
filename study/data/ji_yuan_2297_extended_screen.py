"""Research-only extension of 2286/2288; NASA catalog dates from 1101–1200, L121–207.
JS reimplementation was actually executed; this Python wrapper is a follow-up replay entry, not yet run.
Julian calendar year selection is not Song lunar-year selection.
"""
import csv, runpy
from pathlib import Path
here=Path(__file__).parent
replay=runpy.run_path(str(here/'ji_yuan_2286_replay.py'))['calc']
gate=runpy.run_path(str(here/'ji_yuan_2288_seasonal_gate.py'))['calc']
DATES={1106:"2-5 8-1 12-27",1107:"6-22 12-16",1108:"6-11 12-4",1109:"5-31 11-24",1110:"4-20 5-20 10-15 11-13",1111:"4-10 10-4",1112:"3-29 9-22",1113:"3-19 9-11",1114:"2-7 3-8 8-2 9-1",1115:"1-27 7-23",1116:"1-16 7-11",1117:"1-4 7-1 11-25 12-25",1118:"5-22 11-15",1119:"5-11 11-4",1120:"4-29 10-24",1121:"3-20 4-18 9-13 10-13",1122:"3-10 9-2",1123:"2-27 8-22",1124:"2-17 8-11",1125:"1-6 7-2 8-1 12-26",1126:"6-22 12-15",1127:"6-11 12-5",1133:"2-7 8-2",1134:"1-27 7-23",1135:"1-16 7-12 12-6"}
def jdn(y,m,d):
    a=(14-m)//12
    y+=4800-a
    m+=12*a-3
    return d+(153*m+2)//5+365*y+y//4-32083
def row(i):
    x=replay(i)
    return dict(gate(x), jdn=jdn(1135,1,16)+x['offset_days'])
def main():
    rows=[row(i) for i in range(-420,20)]
    all_matches=[]
    for start,end,expected in [(1106,1127,(272,72,55,16)),(1133,1135,(37,9,7,1))]:
        rr=[x for x in rows if jdn(start,1,1)<=x['jdn']<jdn(end+1,1,1)]
        matches=[]
        for y in range(start,end+1):
            for md in DATES[y].split():
                m,d=map(int,md.split('-'))
                target=jdn(y,m,d)
                v=min(rr,key=lambda x:abs(x['jdn']-target))
                offset=v['jdn']-target
                assert abs(offset)<=1
                if v['eligible']:
                    matches.append([f'{y:04d}-{m:02d}-{d:02d}',v['i'],offset,v['margin'],v['mean_node_distance']])
        counts=(len(rr),sum(x['eligible'] for x in rr),sum(len(DATES[y].split()) for y in range(start,end+1)),len(matches))
        assert counts==expected,counts
        print(start,end,counts)
        all_matches.extend(matches)
    with (here/'ji_yuan_2297_extended_candidates.csv').open(newline='',encoding='utf-8') as f:
        saved=list(csv.reader(f))[1:]
    assert len(saved)==len(all_matches)
    for a,b in zip(saved,all_matches):
        assert a[0]==b[0] and int(a[1])==b[1] and int(a[2])==b[2]
        assert all(abs(float(a[k])-b[k])<=.000501 for k in (3,4))
if __name__=='__main__':main()
