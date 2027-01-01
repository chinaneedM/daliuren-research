# SESSION-3178　两段“干支相会”为什么没有一局重合

2027-01-01 · D8 · [前篇](SESSION-3177-D8-BIFA-23-24-GUIYOU-REVERSE-READING-R1.md) · [程序](research/six-edges-3178-r1.py) · [逐局记录](data/six-edges-3178-r1.json) · [单测](../tests/test_ends_3176.py)

**前段先要干寄与支合，允许任一方往加。后段例子都由支来加干，合的是两上。** 后段与紧邻的“日辰邻近”并读，列出同向九局中的七局。余二局与丙寅四同有支来，又兼下害。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L624-L665)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 48](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/48)与[后段续页](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/49)。承[2674](SESSION-2674-D8-BIFA-CROSS-HARMONY-AND-INNER-OUTER-RELATIONS-R1.md)已有十四局双向代理。H 为寄宫，B 为日支，X、Y 依次是干、支上神，位移 d。六合两支序和为 1，子起零，以下模十二。地支相合与天将六合分开。

### 前段十局

H+B=1，且 X=B 或 Y=H。五个日名各有两种位移。

| 日名 | 支来，X=B | 干往，Y=H |
|---|---|---|
| 乙酉 | 八酉寅 | 六亥辰 |
| 辛卯 | 八卯申 | 六巳戌 |
| 丙申、戊申 | 十申亥 | 四寅巳 |
| 壬寅 | 十寅巳 | 四申亥 |

辛卯四库录“卯加申”，集成作“卯加辛”，下句戌加卯。辛寄戌，两向恰成八、六两局。卯加申进七落六局，已是戌加卯的同盘，无法提供另一方向。壬寅“寅加亥或壬加寅”则能完整分开。

若要求两上也合，必有 2d=0。但 H+B 奇，H 与 B 一奇一偶，互临所需的 d 必奇，零和六都不行。故前段不能直接套上题首伏吟之式，亦不与下段相交。

### 后段与日辰邻近

支来临干 d=B−H，X=B、Y=2B−H。再令 X+Y=1，得 3B−H=1。按六十日筛出九日，每日唯一局。

- 顺邻一步，丙午、戊午十二午未，壬子十二子丑。即前三例。[《直指》壬子十二 L10746](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)引三车一览，分述相邻与上神合。
- 非邻，丙寅四寅亥，丙戌、戊戌八戌卯，壬辰八辰酉。即后四例。虽不相邻，仍是支加干。
- 另有戊寅四寅亥、壬申四申巳。若以“下害”排除，丙寅四也会被删。[《直指》L3243、1964](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)戊寅重上门乱首，壬申重申长生坐空。两条不能证明为何略举。

改作干往，3H−B=1，另得丙寅、戊寅十，壬申十，乙亥、辛巳八。五局均非相邻，与前九局并为十四。[《直指》L2757、4085](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)乙亥明说上神六合兼支财生干鬼，辛巳明说辛往加巳。不能把“五反向”径并入卷末四例的格名。

### 同篇另外两种配对

各自合要求 2H+d=2B+d=1，故 H 与 B 相同或相冲。同宫五局只有一条实际关系，排除后丁丑二、己丑二、癸未二、甲申四、庚寅四全中。交互合只需 H+B+d=1，每日一局，与各自合只有同宫时才能重合。此即“每日皆有”与第二十一法除同宫五日的计数差异。
