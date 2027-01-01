# SESSION-3261　先冲后合与先合后冲，为何都得到六害

2027-01-01 · D8 · [前篇](SESSION-3260-D8-VOL8-WUXING-DAYI-PARALLEL-R1.md) · [程序](research/paired-harms-3261-r1.py) · [逐局记录](data/paired-harms-3261-r1.json) · [单测](../tests/test_harm_readings_3260.py)


《五行大义》卷二 [A 第十二论相害，目录及 L107、109](https://www.shidianguji.com/book/CADAL01025957/chapter/1l3dfs54eqsdl) · [B L158–162](https://www.shidianguji.com/book/CADAL02094362/chapter/1lcshns3dyz9l) · [四库卷一 L575–588](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L575-L588) · [卷五 L504–506](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_005.txt#L504-L506)  
[四库卷七 L411–436](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_007.txt#L411-L436) · [通行卷九 L1079–1106](https://zh.wikisource.org/zh-hans/六壬大全/9) · 《集成》480 册 [114 面](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/114)、[115 面](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/115)

卷一列下排戌至卯，上排酉至辰逆列。将卷七“合冲助仇”的说法放在这六对旁边，可以手算复原。

| 起支 | 先冲 | 再合 | 先合 | 再冲 | 起支对终支本行 |
|---|---|---|---|---|---|
| 戌 | 辰 | 酉 | 卯 | 酉 | 土生金 |
| 亥 | 巳 | 申 | 寅 | 申 | 水受金生 |
| 子 | 午 | 未 | 丑 | 未 | 水受土克 |
| 丑 | 未 | 午 | 子 | 午 | 土受火生 |
| 寅 | 申 | 巳 | 亥 | 巳 | 木生火 |
| 卯 | 酉 | 辰 | 戌 | 辰 | 木克土 |

子作零，冲为 x+6，合为 1−x。两个次序各得 −5−x 和 7−x，模十二相等。两排第 i 列的和也恒为 7。反过来，单由配对不能判断先合还是先冲，更不能推出哪一个在天盘。卷七子畏午、未合午，是从子一侧说明。卷五甲寄寅，冲申，申合巳，也合这条路。

### 与《五行大义》对读

B L159 丑合子而子冲午，午合未而未冲丑，是从两端分别举中介。B 显示“辰酉为害者”，其下却分说卯合戌、辰合酉。辰酉本身是合，从辰合酉再冲才到卯。且 B 有图符缺字与己巳等问题，只把不合处列为待核，未据公式改原字。A、B 在子未例又借君臣、财解释，不能倒推这些比拟就是配对算法。

双向共十二条，生与受生各四，克与受克各二。十二支本行共二十八条有向克，二十六条落在害外。故仅凭克取害既漏又多。反过来，只见申生亥也不能排除申亥为害。卷一逐向分说，卷七把卯辰两向合说，方向是否可并须再看原句。
