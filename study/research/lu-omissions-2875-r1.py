"""Count labels, not inferred same dates. Images are optional for metric replay."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parents[1]
TERMS = "冬至 小寒 大寒 立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪".split()


def source():
    return json.loads((HERE/"data/lu-omissions-2875-r1.json").read_text(encoding="utf-8"))


def need(ok, label):
    if not ok:
        raise ValueError(label)


def check_previews(folder,d):
    """Optional. Expects the recorded local JPEG previews lu-11.jpg ... lu-43.jpg."""
    from PIL import Image
    import numpy as np
    for p,_,_,_,_,w,h,digest in d["pages"]:
        f = Path(folder)/f"lu-{p}.jpg"
        need(sha256(f.read_bytes()).hexdigest() == digest, "preview differs")
        im = Image.open(f)
        need(im.size == (w,h), "size")
        mask = np.array(im.convert("L")) < 150
        for page,j,l,r,t,m,ink in d["grid"]:
            if p != page:
                continue
            k = len(ink)+1
            mid = r-m*(w*.0353)
            edges = np.r_[np.linspace(l,mid,k-m+1)[:-1],np.linspace(mid,r,m+1)]
            body = mask[t+int(.006*h):t+int(.061*h)]
            out = []
            for a,b in zip(edges,edges[1:]):
                pad = .24*(b-a)
                out.append(round(1000*body[:,round(a+pad):round(b-pad)].mean()))
            need(out[:-1] == ink, (p,j))
    return len(d["grid"])


def verify(d=None):
    if d is None:
        d = source()
    paper = d["intro_counts"]
    need(paper == {"total":3095,"different":2613,"equal":482}, "intro")
    need([p[0] for p in d["pages"]] == list(range(11,44)), "coverage")
    grid = {(p,j):ink for p,j,l,r,t,m,ink in d["grid"]}
    need(len(grid) == len(d["grid"]) == 129, "annual groups")
    rows, internal = {}, []
    t = TERMS.index("雨水")
    for page,y,counts,gaps,total,w,h,digest in d["pages"]:
        need(len(digest)==64 and len(counts)==(4 if page<43 else 1), "page")
        need(sum(counts) == total and y == 1516+4*(page-11), "page totals")
        for j,(n,g) in enumerate(zip(counts,gaps,strict=True),1):
            ink = grid[page,j][::-1]
            need(all(sum(v>a for v in ink)==n for a in (18,45,60)), "occupied headers")
            last = max(i for i,v in enumerate(ink) if v>45)
            internal.extend((y+j-1,i+1) for i in range(last) if ink[i]<=45)
            span = [TERMS[i%24] for i in range(t,t+n+g)]
            rows[y+j-1]=(n,g,span)
            t += n+g
    need(internal == [(1570,10)], "internal blank")
    labels = sum(r[0] for r in rows.values())
    gaps = sum(r[1] for r in rows.values())
    hist = Counter(r[1] for r in rows.values())
    need(labels+gaps == paper["total"] and rows[1644][2][-1]=="大寒", "end")
    need((labels,gaps) == (2610,485) and hist == {1:6,2:20,3:15,4:52,5:30,6:6}, "observed")
    cited = {y:set(matches) for years,matches in d["listed"] for y in years}
    need(len(cited)==13 and sum(map(len,cited.values()))==43, "named exceptions")
    gaps_by_year = {y:set(m)|set(d["additional"].get(str(y),[])) for y,m in cited.items()}
    for y,missing in gaps_by_year.items():
        n,g,span = rows[y]
        need(g==len(missing) and len([a for a in span if a not in missing]) == n, "sample")
    need(d["additional"] == {"1601":["夏至"]}, "extra missing heading")
    actual = [x for x in rows[1601][2] if x not in gaps_by_year[1601]]
    need(actual[0]=="立春" and actual[-1]=="大寒" and
         actual[actual.index("芒种")+1]=="大暑", "1601")
    prior = json.loads((HERE/"data/jiashen-print-2872-r1.json").read_text(encoding="utf-8"))
    printed = [r[0] for r in prior["table"]]
    need((len(printed),rows[1644][1]) == (18,5) and
         [x for x in rows[1644][2] if x not in printed] == ["夏至","大暑","大雪","冬至","小寒"],
         "1644 omitted terms")
    return dict(printed=labels, unlisted=gaps, difference=paper["different"]-labels,
                sample_count=sum(rows[y][0] for y in cited), sample_missing=sum(rows[y][1] for y in cited),
                sample_cited=sum(map(len,cited.values())), internal=internal)


if __name__ == "__main__":
    import sys
    print(verify())
    if len(sys.argv)>1:
        print("Replayed",check_previews(sys.argv[1],source()))
