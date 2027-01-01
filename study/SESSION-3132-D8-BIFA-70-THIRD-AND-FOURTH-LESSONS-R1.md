# SESSION-3132　三四课同见日鬼时，空的是哪一层

2027-01-01 · D8 · [前篇](SESSION-3131-D8-BIFA-69-DECAN-TIGER-AND-TWO-GHOSTS-R1.md) · [程序](research/branch-lessons-3132-r1.py) · [逐局记录](data/branch-lessons-3132-r1.json) · [单测](../tests/test_hidden_tiger_3131.py)

**第三、第四课上神都克日干，有三十二局。两神同时旬空，只有甲戌二局。** 两神都克日支只得十局，按各自课下判克又得四十局，均不能同时保住两条原例。

[四库卷十](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L398-L413)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)、[集成页 62](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/62)。四库录文“临干第三四课”，集成、通行作临于。本段两例都在支阳、支阴上看日干之鬼。以 Y 为支上，W 为 Y 上，比较同克干、同克支、Y 克支且 W 克 Y 三式。同克干与同克支交二，和第三式交零，因为同一行不能自克。三十二局有十二伏吟，两位置同字。若要求两个不同鬼支只余二十。

| 日局 | 三四上神 | 旬空 | 天支与座合记 |
|---|---|---|---|
| 乙未十二 | 申酉 | 辰巳 | 00 |
| 甲戌二 | 酉申 | 申酉 | 13 |
| 壬辰十 | 未戌 | 午未 | 12 |
| 壬戌十 | 丑辰 | 子丑 | 12 |

甲戌酉坐戌、申坐酉，所以二者本支都空，只有申兼座空。后两例第二神只坐空，不能算两个本支俱空。[《直指》甲戌二 L2446 与乙未十二 L7226、7236](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)皆引此题，后者还限定身份解释。此处只核鬼的参照对象。

岁破在支上既克日又克支，另得二十八局，年支由支上冲支唯一确定。丙辰十一午临辰，实排午昼青夜合。[卷二 L264、338](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_002.txt#L264-L338)分别将午、辰列为朱雀、勾陈之象，故朱勾相会按支象可读，若按实乘朱雀则不合。与[3129](SESSION-3129-D8-BIFA-67-MONTH-AND-TWO-SEATS-R1.md)申白虎同类。

### 本次更正和验算

三态函数中 1 表示本空，优先于座空。3116 文档另定本空加一、座空加二，故兼空应为 3。新增独立 flags 接口，未改旧函数。复核 [3116](SESSION-3116-D8-BIFA-57-WUZI-WOOD-AND-VOID-R1.md)、[3117](SESSION-3117-D8-BIFA-58-WEALTH-AND-SUBSEQUENT-ROLES-R1.md)、[3130](SESSION-3130-D8-BIFA-68-RESCUE-AND-WEALTH-R1.md) 原已提交数据，只变 8、6、5 个空态串。丁丑十二三传申酉戌改为 132，壬寅一亥寅巳改为 003。新增 720 局十二支共 8640 个神座双标记对查。三四课则由下篇 JS 以旬十支反查独立复算，甲戌二的 13 已有单测。
