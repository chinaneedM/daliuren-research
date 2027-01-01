# SESSION-3399　九丑十日全查，丑加四仲、丑临支与丑发用

2027-01-01 · D8 · [前篇](SESSION-3398-D8-YANGJIU-TOMBS-R1.md) · [程序](research/jiuchou-domain-3399-r1.py) · [逐局记录](data/jiuchou-domain-3399-r1.json) · [单测](../tests/test_jiuchou_3399.py)


[卷八九丑](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_008.txt#L69-L121) · [《集成》480册128面](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/128) · [《直指》原文栏](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/) · [0611](SESSION-0611-GUIDE-VOL2-GAP-BOUNDARIES-NINE-UGLY-REFERENCE-REVIEW-R1.md) · [2697](SESSION-2697-D8-SANYIN-JIUCHOU-LIDE-NOBLE-PRISON-SCOPE-R1.md) · [2698](SESSION-2698-D8-JIUCHOU-SHEHAI-DISCRIMINATORS-AND-NOBLE-PRISON-REVERSE-MAP-R1.md) · [3218](SESSION-3218-D8-BIFA-SIX-TABLES-INDEPENDENT-R1.md)、[3355](SESSION-3355-D8-ZHIZHI-NET-INDEX-R1.md)

卷八列十日，四库转录巳卯、巳酉按五干及《集成》订讹作己卯、己酉。乙己辛三个阴干各配卯酉，戊壬两个阳干各配子午，共十日。五干加四支为九的说法见原注，不用它改十日之数。

### 从十日一百二十局起算

每一天丑临干寄宫、丑临支各一局。五干寄辰未戌巳亥，都在四仲之外，故两项互斥。丑临任一仲则每日四局。若把“丑临日加四仲上发用”合成丑又在干上又坐四仲，解数为零，连乙卯明例也不能容纳。

下表先不加占时。严式取丑本身坐仲发用。增列《订讹》“不发用而临支上者”另支。最右一列只查初传所坐为仲，不要求初为丑。

| 表 | 缺 | 丑入传 | 丑初 | 严式 | 其中临支 | 非初而临支 | 初坐仲 |
|---|---:|---:|---:|---:|---:|---:|---:|
| K | 2 | 29 | 11 | 3 | 0 | 10 | 60 |
| T | 11 | 25 | 10 | 2 | 0 | 10 | 55 |
| D | 0 | 30 | 11 | 3 | 0 | 10 | 59 |
| F | 2 | 32 | 14 | 6 | 3 | 7 | 61 |
| S、Y 各 | 0 | 29 | 11 | 3 | 0 | 10 | 55 |

### 差额在何处

戊子三、戊午三丑亥酉，六表同，丑临卯。壬午十二丑寅卯，丑临子，T 缺。三局都未临本日支。F 另取乙卯、己卯、辛卯三日第三局丑亥酉，丑临本支。五表这三处取亥酉未。原先 2697 直接取传不能判的三局，由此可分别按传表验算。

采用《订讹》两路合取时，K、D、F、S、Y 都得 13 个相同日局，T 可证 12。原因是三卯本来就在临支组内，改初只把它们从“非初而临支”移到严式，未扩大并集。故总数相等绝不能用来验证某一涉害算法。
