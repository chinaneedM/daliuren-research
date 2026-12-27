"""Two Wu days in the NCL ruled manuscript. Keep diagram, gloss and recomputation separate."""
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/wu-returning-2808-r1.json"
P = runpy.run_path(str(HERE / "returning-six-2796-r1.py"))
M = P["M"]
WIT = {"N1-213":6112,"N1-214":6113,"N1-215":6114,"N1-216":6115,"N2-482":6116,"N2-483":6117,"N2-484":6118,"N2-485":6119,"J23":6120,"J24":6121,"J27":6122,"G8":2805,"G9":2806}
READ = [
    ("戊辰", 1, 213, "亥巳戌辰", "戊亥辰戌", "亥巳亥", ["朱勾", "常阴", "朱勾"], "临本临"),
    ("戊戌", 2, 482, "亥巳辰戌", "戊亥戌辰", "巳亥巳", ["常阴", "朱勾", "常阴"], "本临本"),
]


def state(day, triple):
    labels = {"旬空": "本", "临空": "临", "实": "实"}
    return "".join(labels[P["state"](day, x)] for x in triple)


def replay():
    def index(name):
        return json.loads((DATA.parent / name).read_bytes())["rows"]

    scans = {r["key"]: r for r in index("jingwei-union-2806-r1.json")}
    lc = {r["day"]: r for r in index("licheng-61-2777-r1.json") if r["ju"] == 7}
    rows = []
    for day, book, page, upper, lower, triple, pairs, ink_empty in READ:
        assert M["analyze"](day, 6) == (upper, lower, "12", "")
        assert upper[:2] == "亥巳" and all(M["B"].index(x) % 2 for x in upper[:2])
        j = scans[day+"7"]
        assert j["G"] == j["J"] == lc[day]["diagram"] == "巳亥巳"
        assert lc[day]["text_pair"] == "巳亥" and j["model_2524"] == "亥巳亥"
        assert triple == M["chain"](triple[0], 6)
        assert pairs == [M["generals"]("戊", 6, b) for b in triple]
        expected = {M["chain"](s, 6): state(day, M["chain"](s, 6)) for s in upper[:2]}
        supported = [s for s, e in expected.items() if e == ink_empty]
        assert supported == ["巳亥巳"]
        assert (expected[triple] == ink_empty) == (day == "戊戌")
        empty = "".join(b for b, stem in P["xun"](day).items() if stem == "空")
        assert empty == {"戊辰": "戌亥", "戊戌": "辰巳"}[day]
        # 日上克用 tests whether 亥 controls the proposed first branch.
        clash = [x for x in upper[:2] if M["OVER"][M["ELEM"][upper[0]]] == M["ELEM"][x]]
        assert clash == ["巳"]
        rows.append(dict(day=day, pages=[WIT[f"N{book}-{p}"] for p in range(page, page+4)],
                         upper=upper, lower=lower, chart=triple, normalized_pairs=pairs,
                         empty=empty, stated_by_position=ink_empty, calculated_by_sequence=expected,
                         matching_the_gloss=supported, test_day_top_controls=clash,
                         jingwei=j["plate_JG"], licheng=lc[day]["witness"], model=j["model_2524"]))
    # Cross-day swap is a negative control, not an attribution of the mistake.
    assert state("戊戌", rows[0]["chart"]) == rows[0]["stated_by_position"]
    assert state("戊辰", rows[1]["chart"]) != rows[1]["stated_by_position"]
    assert M["HOME"]["戊"] == "巳" and M["shift"]("巳", -6) == "亥"
    assert M["analyze"]("戊辰", 5)[0] == "戌卯酉寅"
    assert M["analyze"]("戊戌", 5)[0] == "戌卯卯申"
    return dict(witnesses=WIT, rows=rows, last_gloss_215="巳亥巳", last_gloss_484="巳加亥",
                limits="七局两图各按其日。文字约束与图读分列。")


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 2 Wu charts / 6 pairs / 4 candidate sequences / 1 internal disagreement")
