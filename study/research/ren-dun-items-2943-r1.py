"""Collate positions, not OCR punctuation. No production calendar dependency."""
# Editorial handles, not a diplomatic transcription. Read within each column top-down.
INDEX = (
    "祭 祈 解 冠 宴 贤 训兵 边境 婚约 人口 医 入学 动土 上梁 补垣 城郭 碓 市 契 交易 "
    "浴 床 甲 狱 恩 孤 政 捕 封拜 赦 诏 雪冤 赏贺 使 裁 赴任 移 井 产室 畜 牧 鱼 "
    "庆赐 幸 扫 容 发 采名 惠庆 正直 军征 经络 嗣 册表 垣墙 财 种 亲民 道涂 出师 公卿 "
    "堤 宣政 宫室 命将 嫁娶 猎"
).split()

# Independent manual observations. WYG locators from KR2m0010_176 with header lines excluded.
# Each row contains line start, line end inclusive, number of cells on the final line.
WYG = {"5b": (92, 96, 3), "6a": (98, 105, 3), "6b": (107, 114, 3), "7a": (116, 117, 1)}
# Page: counts per used column; p.4404 only uses the last column of the page for this list.
PRINT = {4404: [3], 4405: [3]*14, 4406: [3]*7+[1]}
# Independent records of smaller type, keyed by source coordinates (line or page, column, slot).
NOTES_W = [(93,1), (95,1), (95,3), (96,1), (96,2), (100,1), (104,2), (105,1), (113,3)]
NOTES_P = [(4405,1,1),(4405,3,1),(4405,3,3),(4405,4,2),(4405,7,1),
           (4405,11,2),(4405,12,1),(4406,5,3)]


# 1587 image numbering; on image 8 count the right half first.
MING = {7:[2]*9, 8:[2]*20, 9:[2]*4+[1]}
NOTES_M = [(7,2,2),(7,5,2),(7,6,2),(7,7,2),(8,2,2),(8,9,1),(8,10,1),(9,1,2)]


def ming():
    slots = [(img,col,k) for img,sizes in MING.items()
             for col,size in enumerate(sizes,1) for k in range(1,size+1)]
    if len(slots) != len(INDEX):
        raise ValueError("1587 column count mismatch")
    return slots, [slots.index(x)+1 for x in NOTES_M]


def collate():
    lines = [(line, slot) for start, end, final in WYG.values()
             for line in range(start, end+1)
             for slot in range(1, (3 if line != end else final)+1)]
    cells = [(page, col, slot) for page, cols in PRINT.items()
             for col, size in enumerate(cols, 1) for slot in range(1, size+1)]
    rows = list(zip(INDEX, lines, cells, strict=True))
    return rows, [lines.index(x)+1 for x in NOTES_W], [cells.index(x)+1 for x in NOTES_P]


if __name__ == "__main__":
    rows, w, p = collate()
    slots, notes_m = ming()
    for i, (topic, line, cell) in enumerate(rows, 1):
        print(i, topic, line, slots[i-1], cell, "M" if i in notes_m else "-", 'W' if i in w else '-', 'P' if i in p else '-')
    print('WYG', w, '1587', notes_m, '1934', p, 'difference', sorted(set(w)^set(p)))
