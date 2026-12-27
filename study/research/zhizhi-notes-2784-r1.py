"""Compare two independently recorded catalogue digests and historical exception sets."""
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
JU = "一 二 三 四 五 六 七 八 九 十 十一 十二".split()


def digest(records):
    return sha256("".join(s+"\n" for s in records).encode()).hexdigest()


def main():
    o = json.loads((ROOT / "data/zhizhi-notes-2784-r1.json").read_bytes())
    notes = {x["chapter"]: x for x in o["rows"]}
    assert len(notes) == len(o["rows"]) == 10
    full, selected = [], {}
    for i in range(720):
        k, offset = divmod(i, 12)
        day = G[k % 10]+B[k % 12]
        chapter = 191+i
        title = day+"日第"+JU[offset]+"课"
        if chapter in notes:
            x = notes[chapter]
            assert x["title"].count("[1]") == 1
            assert x["title"].replace("[1]", "") == title
            assert (x["line"] is None) == (x["note_url"] is None) == (
                x["noted_sequences"] is None) == (chapter > 502)
            title = x["title"]
            selected[day, (-offset) % 12] = chapter
        full.append(str(chapter)+title)
    assert digest(full) == o["full_sha256"] and digest(full[:312]) == o["upper_sha256"]
    assert len(selected) == 10
    raw = (ROOT / "data/jingwei-bridge-2776-r1.json").read_bytes()
    assert sha256(raw).hexdigest() == "8b0a04ceee37f50ac938d3a967fc5fb1b2a14c7a458b51bbf45ef83936cae98d"
    bridge = json.loads(raw)
    p = "SESSION-2524-JINGWEI-720-DIFFERENCE-INDEX-R1.json"
    old = (ROOT / p).read_bytes()
    assert sha256(old).hexdigest() == bridge["pins"][p]
    index = json.loads(old)
    u = {(x["day"], x["d"]) for x in bridge["rows"] if "U" in x["old"]}
    cross = {(x["day"], x["d"]) for x in index["crosswalk"]}
    residual = {(x["day"], x["d"]) for x in index["residual"]}
    assert (len(u), len(cross), len(residual)) == (7, 24, 9)
    intersect = lambda keys: {selected[k] for k in keys & selected.keys()}
    assert intersect(u) == {245, 808}
    assert intersect(cross) == {435, 517, 808}
    assert intersect(residual) == {245, 448}
    matrix = runpy.run_path(str(ROOT / "research/first-fourth-2779-r1.py"))["witnessed"]()
    affected, sequence_notes = set(), set()
    for (day, d), chapter in selected.items():
        x = matrix[day, d]
        assert x["lesson_match"]
        if not x["trans_match"]:
            affected.add(chapter)
        seq = notes[chapter]["noted_sequences"]
        if seq:
            sequence_notes.add(chapter)
            for q in seq:
                shifts = [(B.index(b) - B.index(a)) % 12 for a, b in zip(q, q[1:])]
                assert (shifts == [d, d]) == (q != "寅辰卯")
        print(chapter, day, (-d) % 12 + 1, x["observed_trans"], x["prior_model_trans"], seq)
    assert sequence_notes == {245, 346, 435, 448, 471}
    assert affected == {245, 435, 448, 517, 808}
    assert sequence_notes - affected == {346, 471}
    chronological = {n: matrix[k] for k, n in selected.items()}
    for n in (245, 448):
        assert notes[n]["noted_sequences"] == [chronological[n]["observed_trans"]]
    assert notes[435]["noted_sequences"] == [chronological[435]["prior_model_trans"]]
    assert notes[346]["noted_sequences"][1] == chronological[346]["observed_trans"]
    assert notes[471]["noted_sequences"] == ["卯亥未"]
    assert chronological[471]["observed_trans"] == "未卯亥"
    assert all(notes[n]["noted_sequences"] is None for n in (517, 808, 819))
    helper = runpy.run_path(str(ROOT / "research/two-upper-2780-r1.py"))
    assert helper["analyze"]("己卯", 7) == ("寅酉戌巳", "己寅卯戌", "3", "12")
    assert helper["chain"]("戌", 7) == matrix["己卯", 7]["observed_trans"] == "戌巳子"
    assert set("亥酉未巳卯") == set(B[1::2]) - {"丑"}
    assert helper["OVER"][helper["ELEM"]["申"]] == helper["ELEM"]["乙"]
    assert helper["OVER"][helper["ELEM"]["申"]] != helper["ELEM"]["己"]
    print("PASS: 720 titles, 312-title prefix, 10 marks, 7 notes read, 5 about transmissions")


if __name__ == "__main__":
    main()
