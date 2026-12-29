"""No-ke reversal: separate a textual classification from the derived branches."""
from pathlib import Path
import runpy

F = runpy.run_path(str(Path(__file__).with_name("fanyin-po-2879-r1.py")))
R, Q, B, need = [F[k] for k in ("R","Q","B","need")]
move, form, home = R["move"], R["form"], Q["HOMES"]


def data():
    return R["read"]("no-ke-2880-r1.json")


def steps(start, step):
    return "".join(move(start,n*step) for n in range(3))


def specialist(day, delta):
    key, u, layer, _ = form(day,delta)
    need(home[day[0]] == day[1] and layer=="无", "common seat and no direct ke")
    positive = Q["STEMS"].index(day[0]) % 2 == 0
    count = steps(u[0],1) if positive else steps(u[3],-1)
    return key, u, count, count[-1]+u[0]*2


def as_well(day):
    _, u, layer, _ = form(day,6)
    need(layer=="无" and day[1] in "丑未", "no-ke reversal only")
    return {"丑":"亥","未":"巳"}[day[1]] + u[2] + u[0]


def rider(branch):
    return next(m for group,m in zip(("申子辰","寅午戌","亥卯未","巳酉丑"),"寅申巳亥")
                if branch in group)


def verify(d=None):
    if d is None:
        d = data()
    six = {k for k in Q["CYCLE"] if form(k,6)[2]=="无"}
    common = {k for k in Q["CYCLE"] if home[k[0]]==k[1]}
    both = common & six
    need(len(six)==6 and six==set(d["zongjing6"])==set(d["yu6"]), "six")
    need(set(d["zongjing8"])==both=={"丁未","己未"}, "two named days")
    need(set(d["jinglan4"])==six-both and len(d["jinglan4"])==4, "four")
    need(set(d["b41_special"]) == common, "five common")
    need(d["na67_special"]==d["jw21_special"], "parallel list")
    alternative = set(d["jw21_special"])
    need(alternative-common=={"辛丑"} and common-alternative=={"癸丑"}, "keep variant")
    need((alternative & six)-both=={"辛丑"}, "incompatible with four plus two")
    need(len(dict(F["walk"](F["data"]()))) + len(six) == 60, "all reversals")
    need(form("癸丑",6)[1:3] == ("未丑未丑","克") and
         form("辛丑",6)[1:3] == ("辰戌未丑","无"), "different preconditions")
    need(R["table"]("癸丑7")==["未丑未"]*4 and R["table"]("辛丑7")==["亥未辰"]*4,
         "two distinct table readings")
    wu = d["wujing"]
    need(wu["homes"] == "".join(home[k] for k in Q["STEMS"]), "Wujing seats")
    need(set(wu["five"]) == common and wu["four"] == d["jinglan4"], "parallel lists")
    results, mismatches = {}, {}
    for k in sorted(six):
        key,u,_,_ = form(k,6)
        well = as_well(k)
        horse = rider(k[1])+u[2]+u[0]
        need(horse == well, "rider comparison")
        if k in both:
            _,_,path,method = specialist(k,6)
            need((path,method)==("未午巳",well), "shared result")
        results[k] = well
        for b,m in R["TABLES"].items():
            if m[key] != well:
                mismatches[k,b] = m[key]
    need(mismatches == {("丁未","T"):"巳丑巳"}, "leave T intact")
    trials = []
    for source,day,g,h,triple in d["examples"]:
        delta = (B.index(g)-B.index(h)) % 12
        key,u,count,seq = specialist(day,delta)
        need(seq==triple and (source=="jw20")== (delta==6), "separate examples")
        trials.append((key,u,count,seq))
    need([p[0] for p in trials] == ["丁未7","己未7","己未3","庚申10"],"examples")
    # Counterfactual only. The text names the first day separately in the list of four.
    _,u,_,_ = form("辛丑",6)
    forced = steps(u[3],-1)[-1] + u[0]*2
    need(forced=="亥辰辰" and results["辛丑"]=="亥未辰","inapplicable extrapolation")
    return dict(wells=results, examples=trials, forced=forced)


if __name__=="__main__":
    print(verify())
