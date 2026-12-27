"""Six no-attack returning plates. Captions and uncertain scan readings are observations."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/returning-six-2796-r1.json"
Z = runpy.run_path(str(HERE / "zhizhi-bubei-2790-r1.py"))
M, B = Z["M"], Z["M"]["B"]
W = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))
# Day, image(s), transcription at the column, qualifications, X加Y after 發用, generals.
PANELS = [
    ("辛未", [5916, 5917], "巳丑辰", "初形近己", "巳亥", "后武"),
    ("丁丑", [5889], "亥未丑", "初浅，暂读亥，另有亥加巳", "丑未", "乙朱"),
    ("己丑", [5738], "亥未丑", "末字稍浅", "亥巳", "蛇六"),
    ("辛丑", [5918, 5781], "□未辰", "初近木疑未，句末形近己", "未巳", "蛇白"),
    ("丁未", [5919], "巳丑丑", "初近己，无明写X加Y", None, "空常"),
    ("己未", [5915], "巳丑丑", "初近己", "巳亥", "白武"),
]


def xun(day):
    start = (B.index(day[1])-M["G"].index(day[0])) % 12
    return {B[(start+i) % 12]: g for i, g in enumerate(M["G"]+"空空")}


def state(day, x):
    h = xun(day)
    if h[x] == "空":
        return "旬空"
    if h[M["shift"](x, 6)] == "空":
        return "临空"
    return "实"


def replay():
    prior = json.loads((DATA.parent / "fanyin-six-day-jinglan-2768-r1.json").read_bytes())
    old = {r["day"]: r for r in prior["model"]["six_rows"]}
    trans = W["witnessed"]()
    overlays = json.loads((DATA.parent / "licheng-overlays-2795-r1.json").read_bytes())["hits"]
    no_ke = {}
    for i in range(60):
        day, j, u = Z["position"](12*i+6)
        _, lo, t, a = M["analyze"](day, 6)
        if t or a:
            continue
        stem = M["ELEM"][day[0]]
        for x in u[1:]:
            assert M["OVER"][M["ELEM"][x]] != stem and M["OVER"][stem] != M["ELEM"][x]
        no_ke[day] = (i, u, lo)
    assert list(no_ke) == [r[0] for r in PANELS] == list(old)
    out = []
    for day, wits, image, reading, word, legend in PANELS:
        i, u, lo = no_ke[day]
        horse = {"丑":"亥", "未":"巳"}[day[1]]
        # The opposing branch gives the ground under the horse, not the horse itself.
        ground = M["shift"](horse, 6)
        assert ground == {"丑":"巳", "未":"亥"}[day[1]]
        triple = horse + u[2] + u[0]
        assert horse not in u and u == old[day]["upper"]
        assert triple == old[day]["well_transmission"] == trans[day, 6]["observed_trans"]
        assert image[1:] == triple[1:] and image[0] in (horse, "□")
        vol = 733 + i//5
        hit = [s.split(":") for s in overlays[str(vol)] if int(s.split(":")[0]) == (i % 5)*12 + 7]
        assert [q[2] for q in hit] == ([word] if word else [])
        normalized = legend.translate(str.maketrans("武乙六白", "玄贵合虎"))
        gen = {b:M["generals"](day[0], 6, b) for b in B}
        compatible = "".join(b for b in B if gen[b] == normalized)
        assert len(compatible) == 1
        row = dict(day=day, witnesses=[f"DLR-WIT-{w}" for w in wits], diagram=image, caution=reading,
                   upper=u, lower=lo, caption=word, caption_line=[vol, int(hit[0][1])] if hit else None,
                   generals_printed=legend, normalized=normalized, branch_from_pair=compatible,
                   from_under=M["shift"](word[1], 6) if word else None,
                   horse=horse, calculated=triple, void_states=[state(day, x) for x in triple],
                   xun_stems="".join(xun(day)[x] for x in triple), zhizhi_start=5+7*(12*i+6))
        if day[1] == M["HOME"][day[0]]:
            assert M["shift"](u[3], -2)+u[0]*2 == triple == "巳丑丑"
        out.append(row)
    assert [q["day"] for q in out if q["branch_from_pair"] != q["horse"]] == ["辛丑"]
    assert [q["day"] for q in out if q["caption"] and q["caption"][0] != q["horse"]] == ["丁丑", "辛丑"]
    assert [q["day"] for q in out if q["xun_stems"][0] == "丁"] == ["己丑", "己未"]
    assert out[3]["void_states"] == ["临空", "实", "旬空"]
    assert out[3]["branch_from_pair"] == "未" and out[3]["from_under"] == "亥"
    return dict(rows=out, xin_chou_candidates=[
        dict(branch=b, over=M["shift"](b, 6), generals=M["generals"]("辛", 6, b), empty=state("辛丑", b))
        for b in "亥未"])


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 60 D6 / 6 no direct or remote / 8 panels / 6 pair inversions / 1 open initial")
