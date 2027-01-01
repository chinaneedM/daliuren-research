# SESSION-3092　游行与落底兼见，八个双空鬼有几个入传

2027-01-01 · D8 · [前篇](SESSION-3091-D8-BIFA-93-94-FEEDING-CHOICES-R1.md) · [脚本](research/double-empty-3092-r1.py) · [逐表与六财例](data/double-empty-3092-r1.json) · [测试](../tests/test_fourth_3090.py)

**甲乙日的八个双空鬼，入传只有两个，都在末传。四课上神能见的那一个反而不入传。** 六张表对八个对象都有完整三传，结论一致。年命另需输入。

[卷十 54b–56b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L971-L1019)、[集成页 69](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/69)和[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)把天盘空、地盘空分论。每支记 1 为仅天支空，2 为仅座空，3 为两者皆空，0 均实。旧文“七八分”“十分”不换成概率。此处见于五处只查干上、支上、三传，按日局和目标支去重。

## 双空鬼的可见范围

接[1092](SESSION-1092-BIFA-94-GHOST-VOID-EXCEPTION-R1.md)、[1103](SESSION-1103-BIFA-94-GHOST-DOUBLE-VOID-DOMAIN-R1.md)。甲乙日 12×12 局各查申酉，288 个位置。仅甲戌、乙亥同属甲戌旬，申酉都是旬空。要座也空，只可能一局申酉各坐本位，二局申坐酉，十二局酉坐申。两日各四个。F/S/Y 各 288 个对象中，实、仅旬、仅座、双空分别 200、40、40、8，见于五处 71、14、10、2。K/T/D 有传残，分母另存。

| 目标 | 四上 | 传序 | 双空鬼出现处 |
|---|---|---|---|
| 甲戌一局申 | 寅寅戌戌 | 寅巳申 | 末 |
| 乙亥二局申 | 卯寅戌酉 | 戌酉申 | 末 |
| 甲戌二局申 | 丑子酉申 | 子亥戌 | 仅第四上神 |

其余五个四上及传俱无。[481 册页 74 上、中栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/74)甲戌一局图与解说明末鬼、昼虎、空亡，分常人与仕宦，亦接[3088](SESSION-3088-D8-BIFA-91-HORSE-TIGER-AND-VOID-R1.md)。[页 77 上栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/77)乙亥二局图及解述退向鬼乡与消魂煞。甲戌一局中巳可克申，乙亥二局传中却无火。是否满足原句“无制伏”还取决于查哪些位置，不能仅看申兼双空就裁定两句优先级。

## 用同一空态回看六财例

六表传序均合[1085](SESSION-1085-BIFA-94-SIX-FORMAL-TRANSMISSIONS-R1.md)所列。财位按日干克该支判断，坐泄另要求财支生所坐之支。

| 日局 | 三传 | 财位 | 三传空态 | 财坐泄 |
|---|---|---|---|---|
| 戊辰九 | 子辰申 | 初 | 000 | 无 |
| 壬午五 | 戌午寅 | 中 | 000 | 中 |
| 壬寅十二 | 辰巳午 | 中末 | 132 | 中 |
| 庚子十二 | 寅卯辰 | 初中 | 001 | 无 |
| 丙午十二 | 申酉戌 | 初中 | 000 | 无 |
| 己酉十二 | 亥子丑 | 初中 | 000 | 无 |

壬寅十二巳财坐辰，辰巳皆空，巳又生辰土；午财坐巳只有座空。丙午十二末戌虽生所坐酉，却非财。财坐泄两例、传中财见空一例，不足以给六例套同一条件。[1086](SESSION-1086-BIFA-94-CROSS-BOOK-WEALTH-CONDITIONS-R1.md)另有异说。

乙酉九局申子辰水局三支皆实，A/B 昼勾贵常、夜贵勾常，C 互换。三将属土的集合不变，夜贵临干却只有 A/B 合。辰为乙财，不能因合水局抹掉逐支关系。下一步查第九十五法的局、目标、中介位置。

运行 `python study/research/double-empty-3092-r1.py` 及 `python -m unittest discover -s tests -p 'test_fourth_3090.py'`。不据古断作现实判断。
