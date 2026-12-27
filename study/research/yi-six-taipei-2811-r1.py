"""Test which sequence a gloss presupposes without emending either diagram."""
from pathlib import Path
import runpy
import json

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/yi-six-taipei-2811-r1.json"
F = runpy.run_path(str(HERE / "jingwei-forks-2809-r1.py"))
M = F["M"]
WIT = {"N1-923":6147,"N1-924":6148,"N1-925":6149,"N1-926":6150,"N1-927":6151,"N3-152":6152,"N3-153":6153,"N3-154":6154,"N3-155":6155}
# Upper then lower in lesson order, initial to final.
READ = {
    "乙酉": ("亥午辰亥", "乙亥酉辰", "亥午丑", "比用知一", "午丑申", "亥午丑"),
    "乙卯": ("亥午戌巳", "乙亥卯戌", "午丑申", "涉害四绝", "戌巳子", "午丑申"),
}


def states(day, seq):
    n = next(i for i in range(60) if M["G"][i % 10]+M["B"][i % 12] == day)
    start = n//10*10
    decan = {M["B"][(start+i) % 12]: g for i, g in enumerate(M["G"])}
    empty = "".join(c for c in M["B"] if c not in decan)
    ground = "".join(M["shift"](c, -7) for c in seq)
    return dict(empty=empty, hidden="".join(decan.get(c, "空") for c in seq),
                ground=ground, pairs=[M["generals"]("乙", 7, c) for c in seq],
                intrinsic=[i+1 for i, c in enumerate(seq) if c in empty],
                seated=[i+1 for i, c in enumerate(ground) if c in empty],
                end_over_start=F["beats"](seq[-1], seq[0]),
                start_over_end=F["beats"](seq[0], seq[-1]))


def replay():
    union = F["PRIOR"]["replay"]()
    assert union == json.loads(F["PRIOR"]["DATA"].read_bytes())
    prior = {r["key"]: r for r in union["rows"]}
    six = json.loads((DATA.parent / "yi-six-2783-r1.json").read_bytes())["rows"]
    eight = json.loads((DATA.parent / "seat-removal-2786-r1.json").read_bytes())["changed"]
    assert len(six) == 6 and len(eight) == 8
    assert {(r["day"], r["ju"]) for r in eight if r["day"][0] == "乙"} == {("乙酉", 6), ("乙巳", 2)}
    rows = []
    for day, (up, lo, chart, title, printed, marked) in READ.items():
        key = day+"6"
        r = prior[key]
        q = F["choose"](day, 7)
        assert (q["upper"], q["lower"], q["attack"]) == (up, lo, "")
        assert r["G"] == printed and r["model_2524"] == marked == chart
        assert marked in union["J_marks"][key]
        blue, = [b for b in six if b["day"] == day]
        assert blue["j_diagram"] == blue["l_diagram"] == "午丑申"
        assert all(x == M["chain"](x[0], 7) for x in [printed, chart])
        views = {seq: states(day, seq) for seq in [printed, chart]}
        a, b = views[chart], views[printed]
        if day == "乙酉":
            assert q["thief"] == "24" and q["same_positions"] == [4] and q["eligible"] == "亥"
            assert up[0] == up[3] and lo[3] == M["HOME"]["乙"]
            changed, = [v for v in eight if v["day"] == day and v["ju"] == 6]
            assert changed["conditional"] == printed and changed["retained"] == up[1] == "午"
            assert a["hidden"][0] == "丁" and a["empty"] == "午未"
            assert a["pairs"] == ["蛇合", "空阴", "后青"]
            assert F["beats"](up[2], up[0]) and F["beats"](up[2], printed[0]) is False
            assert a["end_over_start"] and not b["end_over_start"]
            assert not a["start_over_end"] and b["start_over_end"]
            assert (a["intrinsic"], a["seated"]) == ([2], [3])
            assert (b["intrinsic"], b["seated"]) == ([1], [2])
            texts = dict(chart_923=chart, Ling_924=printed, final_over_initial_924=chart,
                         middle_empty_924=chart)
            pages = [WIT[f"N1-{p}"] for p in range(923, 928)]
        else:
            assert q["thief"] == "23" and not q["same_positions"] and up[0] != up[3]
            assert q["eligible"] == "午戌" and q["by_rank"] == q["by_depth"] == "午"
            assert [q["choices"][c]["depth"] for c in q["eligible"]] == [4, 2]
            assert a["empty"] == "子丑" and a["pairs"][0][0] == "空"
            assert (a["intrinsic"], a["seated"]) == ([2], [3])
            assert (b["intrinsic"], b["seated"]) == ([3], [])
            texts = dict(chart_152=chart, three_distinct_voids_154=chart)
            pages = [WIT[f"N3-{p}"] for p in range(152, 156)]
        rows.append(dict(day=day, comparison=q, NCL_title=title, NCL_pages=pages, NCL=texts,
                         NLC=blue["j_diagram"], NLC_location=blue["j_location"],
                         JG=r["plate_JG"], J=r["J"], J_mark=union["J_marks"][key],
                         G=printed, tests=views))
    return dict(witnesses=WIT, rows=rows, scope="Transcription and conditional comparison only")


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS two Yi plates, four sequences, two directions, separate void tests")
