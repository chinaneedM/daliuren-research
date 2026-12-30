"""Rank thumbnail pairs without transmitting files. Supply 36.png ... 48.png locally."""
from itertools import combinations
from math import sqrt
from pathlib import Path
import argparse

PAGES = range(36,49)
GRIDS = [(12,20),(16,24),(20,32),(24,40),(30,48)]
# Consecutive hand-collated half-leaves. The labels identify text, not scan IDs.
LANDMARKS = (
    "为末传也及返吟", "返吟居易位", "无依伏旁返", "八专两处辛丑",
    "也接庚申己未", "乱首", "天网", "占吉不成大",
    "为末传也及返吟", "返吟居易位", "无依伏旁返", "八专两处辛丑",
    "干并用神之墓及死奇",
)


def repeated(labels=LANDMARKS):
    if len(labels)!=len(PAGES):
        raise ValueError("one landmark per page required")
    pairs=[]
    for p,key in zip(PAGES,labels):
        i=labels.index(key)
        if PAGES[i]<p:
            pairs.append((PAGES[i],p))
    return pairs


def next_after(page,labels=LANDMARKS):
    return labels[PAGES.index(page)+1]


def density(im,cols,rows):
    w,h=im.size
    if im.mode != "RGB" or min(w//cols,h//rows)<1:
        raise ValueError("expected the RGB display raster, larger than the analysis grid")
    n=[0]*(cols*rows)
    ink=[0]*len(n)
    for i,pixel in enumerate(im.tobytes()[::3]):
        y,x=divmod(i,w)
        index=(y*rows//h)*cols+x*cols//w
        n[index]+=1
        ink[index]+=pixel<128
    return [a/b for a,b in zip(ink,n)]


def correlation(a,b):
    if len(a)!=len(b) or not a:
        raise ValueError("incompatible grids")
    m,n=sum(a)/len(a),sum(b)/len(b)
    x,y=[v-m for v in a],[v-n for v in b]
    return sum(i*j for i,j in zip(x,y))/sqrt(sum(i*i for i in x)*sum(j*j for j in y))


def rank(vectors):
    return sorted(((correlation(vectors[i],vectors[j]),i,j)
                   for i,j in combinations(sorted(vectors),2)),reverse=True)


def inspect(directory):
    from PIL import Image  # optional for local scans only
    for grid in GRIDS:
        vectors={}
        for p in PAGES:
            with Image.open(directory / f"{p}.png") as im:
                vectors[p]=density(im,*grid)
        scores=rank(vectors)
        print(grid, len(scores), [(a,b,round(c,5)) for c,a,b in scores[:5]])


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--images",type=Path)
    args=parser.parse_args()
    print("人工逐页核对", repeated())
    print("八专末尾后接",[(p,next_after(p)) for p in (39,47)])
    if args.images:
        inspect(args.images)
