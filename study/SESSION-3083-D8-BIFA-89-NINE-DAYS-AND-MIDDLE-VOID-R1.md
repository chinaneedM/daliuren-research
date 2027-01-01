# SESSION-3083　中空“九日”实列八日，己未的末传另有问题

2027-01-01 · D8 · [前篇](SESSION-3082-D8-BIFA-89-XUNDING-AND-TWO-HORSES-R1.md) · [程序](research/middle-void-3083-r1.py) · [逐表差异](data/middle-void-3083-r1.json) · [单测](../tests/test_home_ding_3081.py)

**保留原字九，另记实列八、复算八。** 未找到可补第九日的证据。上文九个非丁日说的是旬丁入传，与中传空亡的集合不相交。丁亥既有丁神在初，又见中空，说明两项即使同现，也应分位记。

[卷十 48b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L864-L868)“九日”后直入占行人；[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)、[集成 480 册页 68 中栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/68)及[毕法赋电子排本](https://vr-d.com/pdf-file/%E5%8D%A0%E5%8D%9C%2F%E6%AF%95%E6%B3%95%E8%B5%8B.pdf#page=60)有“九日伏吟”，同列八名。电子排本只核检索层，不能独立定本。此前句癸亥如强行并入，干上巳属非伏吟。即另排癸亥伏吟也得丑戌未，子丑空在初，仍不合。

| 实列日 | 依卷五分组 | 旬空 | 中至末 |
|---|---|---|---|
| 癸酉 | 丑戌未 | 戌亥 | 戌刑未 |
| 己未 | 未丑戌 | 子丑 | 丑刑戌 |
| 丙子、戊寅、辛巳 | 巳申寅 | 申酉 | 申刑寅 |
| 丁亥 | 亥未丑 | 午未 | 未刑丑 |
| 甲午 | 寅巳申 | 辰巳 | 巳刑申 |
| 庚戌 | 申寅巳 | 寅卯 | 寅刑巳 |

## 取出末传和“不能刑至”可以并存吗

以上八日均有可排出的末传。条文以中空解释行程受阻，未给出中空改取他支或删末传的操作。按[3062](SESSION-3062-D8-FUYIN-XING-AND-CHONG-R1.md)对照，若将申→寅、未→丑一律说成只有冲而无刑，则须再解释丙子等三日和丁亥为何也在这段统一称刑的例内。这里只是组例语义，证据弱于逐日明称，不能单凭此句裁卷一。

承[2756](SESSION-2756-D8-JIYINGQIAN-WUHUO-V06-CLOSURE-AND-FUYIN-VOID-AUDIT-R1.md)，改用每旬两空的固定序列，从[卷五分组](SESSION-3062-D8-FUYIN-XING-AND-CHONG-R1.md)、[经纬原表栏](SESSION-2524-JINGWEI-EXPLICIT-FUYIN-FANYIN-RULE-CROSSCHECK-R1.json)和[六表](SESSION-3064-D8-SIX-TABLES-AND-THREE-PUNISHMENT-ORDER-R1.md)各算六十日。八组共用部分转录、规则和材料，不作八份独立证据。

- 卷五及六表皆无空 33、仅初空 7、仅中空 8、仅末空 12。经纬原表 34、7、8、11，乙丑辰丑辰与辰丑戌改的是末位。
- T 乙未辰丑未对辰未丑，仍是辰空在初。D 己未未丑亥对未丑戌，仍是丑空在中，但丑不刑亥。故按中空统计全合也会漏校一个末传问题。原图待回核。
- 卷五六丙、六戊皆巳申寅，丙子、戊寅都在八日内。丙以巳禄、申财、寅生论，戊以巳克申、申克寅、寅克戊论。初巳是天盘支，戊寄巳不能把三个传支直接读成甲戊庚。见[49a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L873-L879)。不能用同一三传自动生成相同日干关系。

运行 `python study/research/middle-void-3083-r1.py` 及 `python -m unittest discover -s tests -p 'test_home_ding_3081.py'`。下接返吟“俱空”，分别统计支旬空与所坐为空，不据古断判断真实行止。
