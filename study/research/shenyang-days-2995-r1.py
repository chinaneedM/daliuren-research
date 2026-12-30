"""Compare recorded sexagenary dates, without adjusting the text of either witness."""
from pathlib import Path
import runpy

C = runpy.run_path(str(Path(__file__).with_name("facsimile-choices-2838-r1.py")))["CYCLE"]
# Index 0 is Gengchen month seven. Index 6 is Xinsi month one.
QING = ("庚辰","庚戌","己卯","戊申","戊寅","丁未","丁丑")
JOSEON = ((3,"壬午"),(1,"庚戌"),(1,"己卯"),(1,"戊申"),(1,"戊寅"),(1,"丁未"))
# Printed F03. Sampled entries, NOT consecutive observations.
PRINT = (
    {9:"戊戌"},
    {1:"庚申",29:"戊子"},
    {4:"壬辰",7:"乙未",29:"丁巳"},
    {1:"戊午",15:"壬申",25:"壬午",26:"癸未",27:"甲申",29:"丙戌"},
    {1:"戊子",2:"己丑",7:"甲午",9:"丙申",10:"丁酉",15:"壬寅",21:"戊申",22:"己酉",23:"庚戌",
     24:"辛亥",25:"壬子",26:"癸丑"},
    {1:"丁巳",2:"戊午",3:"己未",26:"壬午",27:"癸未",28:"甲申",29:"乙酉",30:"丙戌"},
    {1:"丁丑"},
)
# F02 before and after the inserted documents. Both sections contain third month 6–7.
EARLY = ({1:"壬子",4:"乙卯",5:"丙辰",6:"丁巳",20:"辛未"},
         {21:"癸酉",22:"甲戌",29:"辛巳",30:"壬午"},
         {1:"癸未",2:"甲申",3:"乙酉",6:"戊子",7:"己丑"},
         {6:"丁酉",7:"戊戌"})
MS = ({1:"戊子",2:"己丑",7:"甲午",9:"丙申",10:"丁酉",15:"壬寅"},{30:"丙戌"},{1:"丁丑"})


def step(d,n):
    return C[(C.index(d)+n)%60]


def diff(a,b):
    return (C.index(b)-C.index(a))%60


def lengths(seq):
    return [diff(a,b) for a,b in zip(seq,seq[1:])]


def start(row):
    v, = {step(gz,1-day) for day,gz in row.items()}
    return v


def offsets(q,rows):
    return [diff(a,start(row)) for a,row in zip(q,rows,strict=True)]


def fit(q,rows):
    """Each row is a day-of-month/label dict. Test all 60 offsets."""
    ref = [(step(a,n-1),v) for a,row in zip(q,rows,strict=True) for n,v in row.items()]
    return {j:sum(step(a,j)==v for a,v in ref) for j in range(60)}


if __name__=="__main__":
    print("early",offsets(("壬子","壬子","壬午","壬午"),EARLY))
    print(QING,lengths(QING))
    dates = [start(row) for row in PRINT]
    print(dates,lengths(dates))
    print("offsets",offsets(QING,PRINT),offsets(QING[4:],MS))
    print("hits",{i:n for i,n in fit(QING,PRINT).items() if n})
    print("end",step(PRINT[-2][30],1),PRINT[-1][1])
