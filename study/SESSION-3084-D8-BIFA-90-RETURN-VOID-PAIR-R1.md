# SESSION-3084　返吟“俱空”须看两层，换初传有时只换空的位置

2027-01-01 · D8 · [前篇](SESSION-3083-D8-BIFA-89-NINE-DAYS-AND-MIDDLE-VOID-R1.md) · [程序](research/fan-void-3084-r1.py) · [六表明细](data/fan-void-3084-r1.json) · [单测](../tests/test_fan_void_3084.py)

**第九十法十一例都可用“每传本支空或座空”解释。三传全是旬空支则一例也没有。** 戊辰哪一支发用有歧异，不能单凭“皆空”定取用。

据[卷十 49b–50a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L881-L892)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)、[480 册页 68](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/68)，列己酉、乙丑、戊辰并戊寅午戌申子、己亥、庚戌、甲辰。卷十“六月十二日”与通行的六月、十二月另存，不依占辞选字。以下 1 为旬空支、2 为支下所坐为空、0 为两者皆无。此处返吟两空类型不相交。

## 从对冲直接证明

返吟第七局，上下差六位。普通递传若初为 p，中为对冲 q，末又为 p，两座也交换。旬空相邻，p、q 不可能同时空。若 p 空必 121，若 q 空必 212，两者都实则 000。六表逐支求地座，再从旬首固定空对独立验算。另取[特殊六日](SESSION-2768-D8-FANYIN-FOUR-SIX-DAY-LAYERING-AND-JINGLAN-IMAGE-R1.md)直接查座。丁丑、丁未 000，己丑 012，己未 011，辛丑 201、辛未 202，无全空。

| 传表 | 可读 | 121 | 212 | 两类合计 |
|---|---:|---:|---:|---:|
| K | 60 | 9 | 8 | 17 |
| T、F、S、Y 各 | 60 | 8 | 8 | 16 |
| D | 58 | 7 | 8 | 15 |

[六表来历](SESSION-3064-D8-SIX-TABLES-AND-THREE-PUNISHMENT-ORDER-R1.md)。原列十一日，除 D 乙丑缺字外，所有可读者均合。另有甲戌、己巳、己卯、庚辰、乙未六表皆合，不能把所举当穷举。

## 两类不一致须分开

1. 戊辰戌亥空，K/T/D/F 巳亥巳 212，S/Y 亥巳亥 121。前者初末巳火生日干，坐亥空，切合正文特指的生气落空。后者初末亥财旬空，生气移到中传。戊戌辰巳空，恰好反转为 121、212。两日对调不改全表总数。参[2135 直指图](SESSION-2135-ZHIZHI-WUCHEN-FANYIN-IMAGE-AND-CROSSBOOK-TRANSMISSION-R1.md)与[2589](SESSION-2589-D8-FANYIN-60-CANDIDATE-DECISION-POLICY-CROSSWALK-R1.md)。此处能识别该句所用支序，不能识别全部涉害法。
2. 乙巳寅卯空，K 卯酉卯使计数多一，D 缺，余表巳亥巳 000。[482 册页 34 上至中栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/34)图题乙巳七局、返吟，传列巳亥巳，发用句亦指巳加亥。四课戌乙、辰戌、亥巳、巳亥，下贼候选戌巳，阴日比巳，卯不在四上。与[1845](SESSION-1845-YISI-VOID-SPECIAL-AND-PARITY-ROLE-SCOPE-R1.md)同。K 仍按转录计，[韩国藏第一册第 21 幅](https://upload.wikimedia.org/wikipedia/commons/5/58/CNTS-00047981958_1_%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8.pdf#page=21)本次未能重开，原图与转录责任未定。

运行 `python study/research/fan-void-3084-r1.py`。下一步检查非返吟盘能否也有首末相同、中传正冲的结构。
