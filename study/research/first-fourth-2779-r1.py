"""First/fourth lesson identity. Negative controls, not an implementation of nine methods."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
LODGE = dict(zip(G, "寅辰巳未巳未申戌亥丑", strict=True))
PHASE = dict(zip(G+B, "木木火火土土金金水水水土木木土火火土金金土水", strict=True))
K = dict(zip("木火土金水", "土金水木火", strict=True))
PINS = json.loads((ROOT / "data/jingwei-bridge-2776-r1.json").read_bytes())["pins"]


def witnessed():
    rows = {}
    for name, pin in PINS.items():
        if not name.endswith("-XUN-120-TEXT-AUDIT-R1.json"):
            continue
        raw = (ROOT / name).read_bytes()
        assert sha256(raw).hexdigest() == pin
        for x in json.loads(raw)["rows"]:
            key = x["day"], x["d"]
            assert key not in rows
            rows[key] = x
    assert len(rows) == 720
    return rows


def h(x, d):
    return B[(B.index(x)+d) % 12]


def candidates(up, low, skip=-1):
    # Remove just one member of the pair for the two negative controls.
    order = [i for i in range(4) if i != skip]
    thieves = [i for i in order if K[PHASE[low[i]]] == PHASE[up[i]]]
    attacks = [i for i in order if K[PHASE[up[i]]] == PHASE[low[i]]]
    positions = lambda v: "".join(str(i+1) for i in v)
    unique = "".join(dict.fromkeys(up[i] for i in thieves or attacks))
    return positions(thieves), positions(attacks), unique


def replay():
    web = witnessed()
    result = []
    for i in range(60):
        g, b = G[i % 10], B[i % 12]
        a, day = LODGE[g], g+b
        for d in range(12):
            upper = h(a, d) + h(a, 2*d) + h(b, d) + h(b, 2*d)
            lower = g + upper[0] + b + upper[2]
            same = upper[0] == upper[3]
            assert same == (upper[2] == a) == (d == (B.index(a)-B.index(b)) % 12)
            if not same:
                continue
            s = web[day, d]
            assert upper[::-1] == s["expected_top"] and lower[::-1] == s["expected_bottom"]
            assert len(set(upper)) == (1 if d == 0 else 2 if d == 6 else 3)
            z, k, priority = candidates(upper, lower)
            first = candidates(upper, lower, 3)[2]
            fourth = candidates(upper, lower, 0)[2]
            same_yinyang = "".join(x for x in priority if B.index(x) % 2 == i % 2)
            result.append(dict(day=day, ju=1+(-d)%12, d=d, upper_1234=upper,
                               lower_1234=lower, thief=z, upper_attack=k, priority=priority,
                               comparable=same_yinyang, omit_fourth=first, omit_first=fourth,
                               lesson_matches=s["lesson_match"], table=s["observed_trans"],
                               model_2524=s["prior_model_trans"]))
    assert len(result) == len({r["day"] for r in result}) == 60
    return result


def check(rows, scans):
    def profile(sample):
        output = []
        for field in ("omit_fourth", "omit_first"):
            changed = [r for r in sample if set(r[field]) != set(r["priority"])]
            missing = [r for r in changed if r["table"][0] in r["priority"]
                       and r["table"][0] not in r[field]]
            output.append((len(changed), len(missing)))
        return output
    ordinary = [r for r in rows if r["d"] not in (0, 6)]
    assert Counter(len(set(x["upper_1234"])) for x in rows) == {1: 5, 2: 5, 3: 50}
    assert Counter("z" if r["thief"] else "k" if r["upper_attack"] else "-"
                   for r in rows) == {"z": 26, "k": 20, "-": 14}
    assert {x["day"] for x in rows if not x["lesson_matches"]} == {"乙未", "戊午", "庚寅"}
    assert profile(rows) == [(8, 3), (9, 6)]
    clean = [x for x in ordinary if x["lesson_matches"]]
    assert len(clean) == 48 and profile(clean) == [(8, 3), (6, 3)]
    assert profile(ordinary) == [(8, 3), (7, 4)]
    controls = {(r["day"], r["ju"]) for r in clean for field in ("omit_first", "omit_fourth")
                if r["table"][0] in r["priority"] and r["table"][0] not in r[field]}
    assert len(controls) == 6
    dual = [r for r in rows if r["thief"] and len(r["priority"]) == 2]
    panels = {("丁卯", 9): "未亥卯", ("己卯", 9): "未亥卯", ("庚午", 11): "申戌子",
              ("癸酉", 9): "酉丑巳", ("乙酉", 6): "午丑申", ("壬辰", 6): "午丑申",
              ("癸卯", 3): "丑亥酉"}
    assert {(x["day"], x["ju"]): x["table"] for x in dual} == panels
    assert all(x["lesson_matches"] and x in ordinary for x in dual)
    assert {x["day"] for x in dual if x["table"] != x["model_2524"]} == {"丁卯", "己卯", "乙酉", "癸卯"}
    assert {x["day"] for x in dual if len(x["comparable"]) == 1} == {"乙酉", "壬辰"}
    assert [x["day"] for x in dual if len(x["comparable"]) == 1
            and x["table"][0] != x["comparable"]] == ["乙酉"]
    actual = {(x["day"], x["ju"]): x for x in scans}
    assert len(actual) == len(scans) == 13 and actual.keys() == controls | panels.keys()
    for x in clean:
        key = x["day"], x["ju"]
        if key in actual:
            chart = actual[key]
            assert chart["diagram"] == x["table"]
            u, seat = chart["text_pair"]
            assert u == x["table"][0]
            if seat == "?":
                assert key == ("癸酉", 9) and h(u, -x["d"]) == "巳"
            else:
                assert h(seat, x["d"]) == u
    for x in dual:
        assert x["table"][0] in x["priority"]
        assert "".join(h(x["table"][0], i*x["d"]) for i in range(3)) == x["table"]
    ctr = {x["day"]: x for x in rows}
    assert ctr["乙巳"]["upper_attack"] == "4" and ctr["乙巳"]["omit_fourth"] == ""
    assert ctr["乙丑"]["thief"] == "1" and ctr["乙丑"]["omit_first"] == ""
    print("PASS 720 -> 60 -> 7; changed/lost first by hypothetical omission of IV then I")
    print("all", profile(rows), "ordinary", profile(ordinary),
          "ordinary without lesson anomalies", profile([x for x in ordinary if x["lesson_matches"]]))


if __name__ == "__main__":
    result = replay()
    evidence = json.loads((ROOT / "data/first-fourth-2779-r1.json").read_bytes())
    assert evidence["rows"] == result
    check(result, evidence["panels"])
