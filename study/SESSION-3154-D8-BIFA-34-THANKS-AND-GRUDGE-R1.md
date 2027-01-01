# SESSION-3154　己巳日申加谁，乙日午加亥为何止四例

2027-01-01 · D8 · [前篇](SESSION-3153-D8-BIFA-34-GENERALS-AND-TRANSMISSIONS-R1.md) · [程序](research/chain-grudge-3154-r1.py) · [逐局记录](data/chain-grudge-3154-r1.json) · [单测](../tests/test_double_drain_3151.py)

**己巳日申加巳，才有传申亥寅。** 四库录作申加己，若按天干寄宫照读，会换到同日昴星。两局偏偏都是申发用，仅核发用查不出差别。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L1016-L1019)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 54](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/54)。集成页下文作申加巳。[《直指》己巳十 L1497、1508，十二 L1530、1532](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)前局引课经明写申加巳，后局以中申、干上申及虎视等论虎数。这里核传序，虎数另见[3113](SESSION-3113-D8-BIFA-54-TIGER-COUNTS-AND-SCOPES-R1.md)。电子录本不足以判原刻字形。

| 读法 | 盘 | 六表 | 第一个分歧 |
|---|---|---|---|
| 申加己，即申加未 | 十二局，干上申 | 申申午 | 初中同金 |
| 申加巳 | 十局，干上戌 | 申亥寅 | 申金生亥水 |

### 六乙同一位移，谁真的用午

午加亥为退五即第六局，同为干上亥。六表逐一相同。

- 乙卯、乙巳、乙未、乙亥皆午丑申。乙木生午火，午生丑，丑生申，申克乙。原举四日全合。
- 乙丑取卯戌巳，第一步乙与卯比和。乙酉取亥午丑，亥反生干。两局都有天盘午加亥，却非发用。
- 换到第五局，乙丑、乙酉在 D/F/S/Y 又能合格，取巳丑酉。K/T 作巳酉丑，初火克中金。支集相同不足以保证这条有向关系。

### 第三步走完，结论有多少是重复信息

以干五行为 0，生为进一、克为进二。三步连续相生得初 1、中 2、末 3，则末克干且初克末。反过来，若只给初生中、中生末与末克干，初亦必为 1。两种表述互推。程序遍历干、初、中、末的 625 种五行赋值，恰五个同构解。不能把“末反克日”再计成独立证据。

按三步连续相生查全表，K/T 各 10，D 13，F/S/Y 各 12。除前述两乙，D 独多戊戌十申亥寅，余五表亥寅巳。旧[2665](SESSION-2665-D8-BIFA-GENERATION-CONTROL-DUAL-PATHS-R1.md)取传代理 11 至 12 的范围只约束当时的候选域，不约束各表。各局的神座空位另存，不从命中数推断事应。
