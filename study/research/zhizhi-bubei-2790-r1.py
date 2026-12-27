"""Bounded index for the Daizhige transcription. No source text is distributed."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/zhizhi-bubei-2790-r1.json"
M = runpy.run_path(str(HERE / "two-upper-2780-r1.py"))
NUM = "一 二 三 四 五 六 七 八 九 十 十一 十二".split()
# Longest expressions first. Do not treat 陰陽不備 as a declaration of 陽不備.
LEX = re.compile("阴阳不备|非不备|[阴阳](?:课|神|既)?不备|不备在[阴阳]|攻其不备|财爻不备|天地不备|凡事不备|不备")
SIDE = re.compile("[阴阳](?:课|神|既)?不备|不备在[阴阳]")
CONTRAST = re.compile("[两二][阴阳]争一?[阴阳]|二[阴阳][包夹][阴阳]")


def position(i):
    n, j = divmod(i, 12)
    day = M["G"][n % 10] + M["B"][n % 12]
    u = M["analyze"](day, (-j) % 12)[0]
    return day, j+1, u


def read(lines):
    """Exactly the 5040 lines in the observation, without Lnn prefixes."""
    assert len(lines) == 720 * 7
    exceptions, hits, nearby, irregular = {}, [], [], {}
    notes = []
    for i in range(720):
        day, ju, u = position(i)
        start = 7*i
        block = [re.sub(r"\s+", "", x) for x in lines[start:start+7]]
        assert block[1].startswith("课体") and block[2].startswith("课义")
        assert block[3].startswith("解曰") and block[5].startswith("天时") and block[6].startswith("毕法")
        if not block[4].startswith("断曰"):
            irregular[str(start+9)] = block[4][:2]
        if block[0] != f"{day}日第{NUM[ju-1]}局干上{u[0]}":
            exceptions[str(start+5)] = block[0]
        for k, line in enumerate(block):
            for match in LEX.finditer(line):
                hits.append([start+k+5, match.start()+1, match[0]])
            for match in CONTRAST.finditer(line):
                nearby.append([start+k+5, match[0]])
        notes.extend(block)
    return dict(normalized_sha256=hashlib.sha256("\n".join(notes).encode()).hexdigest(),
                header_exceptions=exceptions, other_prefix=irregular, hits=hits, contrasts=nearby)


def index(obs):
    rows = {}
    for i in range(720):
        day, j, u = position(i)
        rows[day, j] = dict(line=5+i*7, upper=u, scope=len(set(u)) == 3,
                            title=False, found=False, sides=[])
    for n, col, phrase in obs["hits"]:
        i, k = divmod(n-5, 7)
        assert k and col > 0 and LEX.fullmatch(phrase)
        day, j, _ = position(i)
        r = rows[day, j]
        r["found"] = True
        if k == 1:
            r["title"] = True
        if SIDE.fullmatch(phrase):
            r["sides"].append((n, phrase[-1] if phrase.startswith("不") else phrase[0]))
    return rows


def validate(obs):
    exceptions = {str(341+7*j): f"戊寅日第{num}局干上{position(48+j)[2][0]}" for j, num in enumerate(NUM)}
    exceptions.update({"1853": "丙戌日第一局干上辰", "1923": "丙戌日第屮一局干上未",
                       "2567": "甲午日第七局干上寅", "3470": "乙巳日第曰局干上丑",
                       "3701": "戊申日第一局干上辰"})
    assert obs["header_exceptions"] == exceptions
    assert obs["other_prefix"] == {"2655": "继曰", "4447": "断日"}
    rows = index(obs)
    assert len(obs["hits"]) == 153 and len({n for n, _, _ in obs["hits"]}) == 150
    assert len({(n, col) for n, col, _ in obs["hits"]}) == 153
    assert Counter((x["scope"], x["title"], x["found"]) for x in rows.values()) == {
        (True, True, True): 84, (True, False, True): 2, (True, False, False): 14,
        (False, True, True): 2, (False, False, True): 2, (False, False, False): 616}
    assert {k for k, r in rows.items() if not r["scope"] and r["title"]} == {("己巳", 2), ("癸丑", 11)}
    assert {k for k, r in rows.items() if r["scope"] and r["found"] and not r["title"]} == {
        ("乙未", 4), ("戊子", 8)}
    assert all(r["scope"] for r in rows.values() if r["sides"])
    ids = [n for r in rows.values() for n, _ in r["sides"]]
    assert ids == [153, 352, 821, 969, 1208, 1892, 2075, 3139, 3181, 3804, 3887, 3888, 4455, 4958, 4980]
    assert sum(bool(r["sides"]) for r in rows.values()) == 14
    assert [n for n, s in obs["contrasts"] if "争" in s] == [618, 660, 702, 3530]
    return rows


if __name__ == "__main__":
    obj = json.loads(DATA.read_bytes())
    if len(sys.argv) == 2:
        assert read(Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()) == obj["observation"]
    result = validate(obj["observation"])
    assert obj["scope_keys"] == [f"{d}{j}" for (d, j), r in result.items() if r["scope"]]
    print("PASS 720 positions / 100 structural / 84 titles + 2 body only / 15 side hits in 14 positions")
