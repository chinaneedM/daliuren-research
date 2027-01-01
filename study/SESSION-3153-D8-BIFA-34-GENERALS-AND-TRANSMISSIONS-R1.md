# SESSION-3153　同是贵勾常，为什么既能伤癸又能生金

2027-01-01 · D8 · [前篇](SESSION-3152-D8-BIFA-35-WARRIOR-ON-FIRST-R1.md) · [程序](research/seated-generals-3153-r1.py) · [逐局记录](data/seated-generals-3153-r1.json) · [单测](../tests/test_double_drain_3151.py)

**癸酉五的两种读法可以同盘复算。** 一条从天将直接到日干，另一条先看三传合局。两段评语各有对象，不能把两条路折算成一个总分。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L989-L1014)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 54](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/54)、[集成上接](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/53)及[《直指》癸酉五 L2241、2245 与癸未五 L4494、4498、4502](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)。

### 先查三癸，再拿第四课对照

| 第五局 | 三传 | 旬空与落空 | 昼将 |
|---|---|---|---|
| 癸酉、癸丑、癸巳 | 六表巳丑酉 | 均 000 | 贵人、勾陈、太常 |
| 癸未 | K/T/D/F 巳丑酉 | 201 | 同上 |
| 癸未 | S/Y 卯亥未 | 未成金局 | 不沿用上行 |

昼贵巳，三将以[卷二土属](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_002.txt#L899-L901)计。三土各克癸水，这是卷九“皆来伤日”可复原的一层。巳火、丑土、酉金本来不是逐支皆金，取三合从革后才有土生金、金生癸这一层。《直指》癸酉专讲后者，癸未先讲同法，又指出酉空、丑克干和旦将再克。癸未旬空申酉，初巳坐酉，末酉本空。**限定干上酉、三传成金且神座皆实时，六表均只原列三例。** 巳丑酉位次固定时 B 把全土放到夜，A、C 皆在昼。逐局文件 profiles 按巳丑酉固定顺序，即使第九局也非按实际传序，earth 依次存对金、对癸三项。

### 将所乘的支，未必就是干支上

癸亥四夜，干上戌乘青龙，支上申乘白虎。癸卯六夜，正好干上申虎、支上戌龙。壬寅、壬子三夜都戌加子，戌申午，初青龙、中白虎。但壬寅支上子，壬子支上戌，不应把前两例的干支位置一并移过来。

丙申十申亥寅，末寅为丙长生，夜乘白虎，旬遁壬。能克丙火的是壬水，白虎金并不克火。初申上下为夜蛇与巳，均属火，另有亥鬼居中。与[《直指》L7406](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)相符。参[2665](SESSION-2665-D8-BIFA-GENERATION-CONTROL-DUAL-PATHS-R1.md)。

### 三重不等于三传全乘

六戊伏吟巳申寅，昼勾白蛇、夜朱后青。中传申加申乘虎，末寅加寅夜乘龙。[青龙家寅](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_002.txt#L821-L823)、[白虎家申](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_002.txt#L929-L930)，天支、地座、本家将名在同一传重合，足以给“三重”一个解释。若按三传分别乘虎或龙，则一盘三将各异，全部失败。此解释保留为候选，不套[3113](SESSION-3113-D8-BIFA-54-TIGER-COUNTS-AND-SCOPES-R1.md)的虎视计数。
