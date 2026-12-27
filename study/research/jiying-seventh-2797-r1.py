"""Index the relocated Wuyin/Jimao run. The scan is never filled from the table."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/jiying-seventh-2797-r1.json"
A = runpy.run_path(str(HERE / "seat-removal-2786-r1.py"))
M = A["m"]
WUYIN = [
    (3, 62, 5874, "重审", "戌午寅"), (7, 3, 5921, "重审", "子未寅"),
    (7, 4, 5922, "无依", "寅申寅"), (7, 6, 5923, "知一", "子巳戌"),
    (7, 7, 5924, "虎视", "丑午酉"), (7, 10, 5925, "弹射", "亥寅巳"),
    (7, 11, 5926, "重审", "辰午申"), (7, 12, 5927, "重审", "辰巳午")]
JIMAO = list(zip([7]*12, [14, 15, 16, 17, 18, 20, 21, 23, 26, 27, 28, 30], range(5928, 5940),
                 "自信 重审 见机 弹射 见机 重审 无依 知一 见机 重审 弹射 重审".split(),
                 "卯子午 丑子亥 丑亥酉 子酉午 未卯亥 戌巳子 卯酉卯 巳戌卯 未亥卯 酉子卯 亥丑卯 辰巳午".split(),
                 strict=True))


def replay():
    table = A["base"]["witnessed"]()
    result = []
    for day, offset, panels in [("戊寅", 5, WUYIN), ("己卯", 1, JIMAO)]:
        for j, (vol, p, w, name, x) in enumerate(panels, offset):
            d = (1-j) % 12
            u, l, t, a = M["analyze"](day, d)
            if j != 1 and not (day == "戊寅" and j == 9):
                assert M["chain"](x[0], d) == x
            result.append(dict(day=day, ju=j, volume=vol, page=p, witness=f"DLR-WIT-{w}",
                               name=name, scan=x, upper=u, lower=l, thief=t, attack=a,
                               anchors_calculated=u[::2], jingwei=table[day, d]["observed_trans"]))
    assert len({(r["volume"], r["page"]) for r in result}) == 20
    assert [(r["day"], r["ju"]) for r in result if r["scan"] != r["jingwei"]] == [("戊寅", 10)]
    index = {(r["day"], r["ju"]): r for r in result}
    trial = next(x for x in A["replay"]()["changed"] if x["day"] == "戊寅")
    r = index["戊寅", 10]
    assert r["scan"] == trial["conditional"] == "亥寅巳" and r["jingwei"] == trial["table"] == "申亥寅"
    assert r["upper"] == "申亥巳申" and r["lower"] == "戊申寅巳" and r["thief"] == "4" and not r["attack"]
    assert M["HOME"]["戊"] == r["lower"][3] and trial["assumed_route"] == "stem_over_remote"
    assert M["chain"]("申", 3) == r["jingwei"]
    for j, pos, char in [(5, "14", "attack"), (9, "134", "thief")]:
        r = index["己卯", j]
        assert r[char] == pos and set(r["upper"][int(i)-1] for i in pos) == set("未" + ("卯" if j == 5 else "亥"))
    ninth = index["己卯", 9]
    assert ninth["attack"] == "" and ninth["scan"] == "未亥卯"
    assert A["base"]["candidates"](ninth["upper"], ninth["lower"], 3)[2] == "亥未"
    assert [M["generals"]("己", 4, b) for b in ninth["scan"]] == ["青后", "蛇合", "玄虎"]
    prior = json.loads((DATA.parent / "returning-triads-2787-r1.json").read_bytes())["rows"]
    print9 = next(x for x in prior if x["day"] == "己卯" and x["ju"] == 9)
    assert print9["printed"] == "亥卯未" and print9["table"] == ninth["scan"]
    return dict(entries=result, bridges=[5920, 5940, 5941], count_phrases={"己卯5": "二上剋下俱比",
                "己卯9": "二上剋上俱比"}, conditional_2786=trial["conditional"],
                tanyuan_jimao9=print9["printed"], table_source=A["replay"]()["table_source"])


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 20 positions / Wuyin 10 conditional confirmed in scan / Jimao 9 double upper preserved")
