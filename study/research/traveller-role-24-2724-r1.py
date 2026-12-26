"""Research-only replay: fixed old candidate vectors, not a transmission engine."""
import json
from pathlib import Path
B="子丑寅卯辰巳午未申酉戌亥"
lodging=dict(zip("甲乙丙丁戊己庚辛壬癸","寅辰巳未巳未申戌亥丑"))
def h(x,d): return B[(B.index(x)+d)%12]
def four(day,d):
    a=h(lodging[day[0]],d); b=h(day[1],d)
    return a+h(a,d)+b+h(b,d)
def chain(x,d): return x+h(x,d)+h(h(x,d),d)
def main():
    p=Path(__file__).resolve().parents[1]/"data"/"traveller-chapter-role-and-24-2724-r1.json"
    data=json.loads(p.read_text(encoding="utf-8"))
    total=0
    for g in data["groups"]:
        day=g["day"]
        assert lodging[day[0]]==day[1]
        assert len(g["chains_D0_to_D11"])==12
        hits=[d for d,t in enumerate(g["chains_D0_to_D11"]) if t[-1]==h(day[1],d)]
        assert hits==g["matching_D"], (day,hits)
        total+=len(hits)
    assert total==24
    for day,d,f,t,s,l in data["ordinary"]:
        assert four(day,d)==f, (day,d,four(day,d),f)
        assert chain(t[0],d)==t
    assert four("庚午",11)=="未午巳辰" and chain("午",11)=="午巳辰"
    assert four("庚午",9)=="巳寅卯子" and chain("巳",9)=="巳寅亥"
    assert four("辛未",9)=="未辰辰丑" and chain("亥",9)!="亥未未"
    assert h("巳",7)=="子" and h("巳",6)!="子"
    assert h("辰",10)=="寅" and h("戌",10)=="申"
    assert h("辰",4)=="申" and h("戌",4)=="寅"
    print("PASS: 60 fixed candidates, 24 matches, 15 ordinary chains, coordinate controls")
if __name__=="__main__": main()
