"""Six Yi days at offset 7. Compare readings without filling missing panels."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
a = runpy.run_path(str(HERE / "yi-seat-2782-r1.py"))
m, B, G = a["m"], a["B"], a["G"]


def thief_depth(x, d):
    places = [m["shift"](x, j) for j in range(-d, 0)]
    return "".join(y for p in places for y in p + G if m["HOME"].get(y, y) == p
                   and m["OVER"][m["ELEM"][y]] == m["ELEM"][x])


def voids(day, seq, d):
    # Derive the xun head from the day, then separate empty branches and seats.
    head = B.index(day[1])-G.index(day[0])
    empty = {B[(head-i) % 12] for i in (1, 2)}
    return [x in empty for x in seq], [m["shift"](x, -d) in empty for x in seq]


def main():
    src = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))["witnessed"]()
    data = json.loads((HERE.parent / "data/yi-six-2783-r1.json").read_bytes())
    rows = data["rows"]
    assert len(rows) == 6 and {x["day"] for x in rows} == {"乙"+x for x in B[1::2]}
    missing, table_diff, model_diff, group = set(), set(), set(), {}
    for x in rows:
        day = x["day"]
        u, l, thief, attack, same, direct, match, after = a["controls"](day, 6)
        group[day] = (thief, attack, direct, match)
        y = src[day, 7]
        assert y["lesson_match"] and u == y["observed_top"][::-1] and l == y["observed_bottom"][::-1]
        first, seat = x["l_use"]
        assert m["shift"](seat, 7) == first and first in direct
        seq = x["l_diagram"]
        assert m["chain"](first, 7) == seq == ("卯戌巳" if day == "乙丑" else "午丑申")
        if x["j_diagram"] is None:
            assert x["j_location"] is None and x["j_title"] is None
            missing.add(day)
        else:
            assert x["j_diagram"] == seq and x["j_location"] and x["j_title"]
        if y["observed_trans"] != seq:
            table_diff.add(day)
        if y["prior_model_trans"] != seq:
            model_diff.add(day)
        assert same == (day == "乙酉")
        assert after == ("午" if same else direct)
    assert group == {
        "乙丑": ("24", "", "午卯", "卯"), "乙亥": ("23", "", "午", ""),
        "乙酉": ("24", "", "午亥", "亥"), "乙未": ("2", "34", "午", ""),
        "乙巳": ("2", "34", "午", ""), "乙卯": ("23", "", "午戌", ""),
    }
    assert (missing, table_diff, model_diff) == ({"乙巳"}, {"乙卯"}, {"乙酉"})
    assert src["乙卯", 7]["observed_trans"] == "戌巳子"
    assert src["乙酉", 7]["prior_model_trans"] == "亥午丑"
    assert [thief_depth(x, 7) for x in "午戌"] == ["亥壬子癸", "卯乙"]
    assert voids("乙卯", "午丑申", 7) == ([False, True, False], [False, False, True])
    assert voids("乙卯", "戌巳子", 7) == ([False, False, True], [False, False, False])
    assert m["generals"]("乙", 7, "午") == "空阴"
    print("PASS. Licheng 6, Jiying 5 read, 1 unknown. Table diff", table_diff,
          "model diff", model_diff, "Yimao lower attack paths 4:2")


if __name__ == "__main__":
    main()
