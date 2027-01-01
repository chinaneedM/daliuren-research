#!/usr/bin/env python3
"""Independent finite-domain check for SESSION-3457.

Checks the ten stem-to-home phase relations, the sexagenary six Yi/six Gui
sets, and the six cited Yi plus six Gui Fuyin transmission sequences.
This is a bounded rule audit, not a full Jiuzongmen chart engine.
"""
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
HOMES = dict(zip(STEMS, "寅辰巳未巳未申戌亥丑"))
ELEMENT = dict(zip(STEMS, ["木", "木", "火", "火", "土", "土", "金", "金", "水", "水"]))
ELEMENT.update(dict(zip(BRANCHES, ["水", "土", "木", "木", "土", "火", "火", "土", "金", "金", "土", "水"])))
KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}
SHENG = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
PUNISH = dict(zip(BRANCHES, "卯戌巳子辰申午丑寅酉未亥"))
OPPOSITE = dict(zip(BRANCHES, "午未申酉戌亥子丑寅卯辰巳"))
SELF_PUNISH = set("辰午酉亥")


def relation(a, b):
    ea, eb = ELEMENT[a], ELEMENT[b]
    if KE[ea] == eb:
        return "a克b"
    if KE[eb] == ea:
        return "b克a"
    if SHENG[ea] == eb:
        return "a生b"
    if SHENG[eb] == ea:
        return "b生a"
    return "比和"


def sexagenary_cycle():
    return [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]


def yi_sequence(day):
    # Six-Yi overcoming Fuyin path cross-checked against
    # Daqianjuan 7: initial stem-home 辰; middle is day branch;
    # if that branch self-punishes, terminate by its clash, otherwise
    # terminate by its directed punishment target.
    first = HOMES[day[0]]  # 乙寄辰；乙木克辰土
    middle = day[1]
    last = OPPOSITE[middle] if middle in SELF_PUNISH else PUNISH[middle]
    return first, middle, last


def main():
    days = sexagenary_cycle()
    yi = [day for day in days if day[0] == "乙"]
    gui = [day for day in days if day[0] == "癸"]
    assert len(days) == 60
    assert len(yi) == len(gui) == 6

    # Only Yi and Gui produce a stem-vs-home overcoming relation.
    for stem in STEMS:
        rel = relation(stem, HOMES[stem])
        if stem == "乙":
            assert rel == "a克b", (stem, HOMES[stem], rel)
        elif stem == "癸":
            assert rel == "b克a", (stem, HOMES[stem], rel)
        else:
            assert rel not in ("a克b", "b克a"), (stem, HOMES[stem], rel)

    # In a Fuyin chart, the four lesson lower/upper pairs reduce to:
    # day stem -> stem's home; home -> itself; day branch -> itself; branch -> itself.
    # Thus only the first lesson can overcome, and only on the six Yi/six Gui days.
    for day in days:
        stem, branch = day[0], day[1]
        lessons = [
            (stem, HOMES[stem]),
            (HOMES[stem], HOMES[stem]),
            (branch, branch),
            (branch, branch),
        ]
        overcoming = [
            i for i, (lower, upper) in enumerate(lessons, start=1)
            if relation(lower, upper) in ("a克b", "b克a")
        ]
        expected = [1] if stem in ("乙", "癸") else []
        assert overcoming == expected, (day, lessons, overcoming, expected)

    expected_yi = {
        "乙丑": ("辰", "丑", "戌"),
        "乙亥": ("辰", "亥", "巳"),
        "乙酉": ("辰", "酉", "卯"),
        "乙未": ("辰", "未", "丑"),
        "乙巳": ("辰", "巳", "申"),
        "乙卯": ("辰", "卯", "子"),
    }
    assert {day: yi_sequence(day) for day in yi} == expected_yi

    # All six Gui days use 丑 as the overcoming place, then exhaust 丑戌未.
    assert {day: ("丑", PUNISH["丑"], PUNISH[PUNISH["丑"]]) for day in gui} == {
        day: ("丑", "戌", "未") for day in gui
    }

    # The directed map preserves 子卯 mutual punishment and the two triads.
    # Distinguish the no-overcoming 丁卯 control from the overcoming 乙卯 case:
    # 丁卯 begins 卯子 and cuts the mutual-punishment loop by冲午;
    # 乙卯 begins at the overcoming place 辰, then returns to day-branch 卯,
    # so its cited six-Yi sequence ends at the first punishment target 子.
    assert ("卯", "子", "午") == ("卯", PUNISH["卯"], OPPOSITE["子"])
    assert expected_yi["乙卯"] == ("辰", "卯", "子")
    assert PUNISH["子"] == "卯" and PUNISH["卯"] == "子"
    assert [PUNISH[x] for x in "寅巳申"] == list("巳申寅")
    assert [PUNISH[x] for x in "丑戌未"] == list("戌未丑")
    assert all(PUNISH[x] == x for x in SELF_PUNISH)
    print("PASS: 60-day cycle; 10 stem-home relations; 6 Yi sequences; 6 Gui sequences; directed punishment map.")


if __name__ == "__main__":
    main()
