# SESSION-3190　同一丁卯十二局，为什么既能夹全又说缺未

2027-01-01 · D8 · [前篇](SESSION-3189-D8-BIFA-19-TWO-WAYS-OF-FEEDING-R1.md) · [程序](research/pair-clamp-3190-r1.py) · [逐局记录](data/pair-clamp-3190-r1.json) · [单测](../tests/test_clamp_3189.py)

**用日支卯和丁寄未夹，辰巳午正好填满。改用支上辰、干上申夹，辰成为端点，中间少未。** 这一次能用两段明确文字把两种取法落实到同一张盘，差异无需诉诸三传异本。

[卷八连珠 L701–717](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_008.txt#L701-L717)、[卷九 L572–575](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L572-L575)、[集成页 47 末](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/47)，对照[0258](SESSION-0258-JINZHEN-VOL4-P174-CONTEXT-REVERSAL-RESCUE-R1.md)、[0263](SESSION-0263-JINZHEN-VOL4-PP179-180-FIRST-MODERN-CASE-DATE-AUDIT-R1.md)。仅校“夹定”位置。与一支同时受座和将克的“夹克”分开。

### 三种可复验的夹法

限定三传为依次相连的三支，可进可退。端点选两上，另整套换成干寄和日支。只查短弧，不另把长弧翻转来凑。

- **全**。两端相距四步，三传都在开区间，恰填三位。
- **端缺**。仍距四步，一传等于端点，另两传在中间，少一位。数据“端未”即缺未。
- **内缺**。相距五步，四个内位填了三个，未占端点。数据“内辰”即缺辰。

卷八三例癸酉十二两上寅戌夹亥子丑、庚子二未亥夹戌酉申、甲午十二卯未夹辰巳午，均只有两上能夹全。换成下位，每例都有一传落端。三例中前两例也见[《直指》L2390、8151](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)。

### 同盘异解与异盘同称

- 丁卯十二，六表同为辰巳午。卷八 L709–711 明说少未。[《直指》L1038](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明以未、卯夹，不列空位。这直接支持两种端点，不必改动“未”字。年命填实是另加条件。
- 壬辰十二，两上子巳，传丑寅卯，缺辰。[《直指》L6565](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明列两上且虚一，正是第三种。换下位亥辰也少一位，但缺的是子。单数“缺一”不足以定待填之支。

### 六表查全

| 表 | 两上全、端缺、内缺 | 下位全、端缺、内缺 |
|---|---|---|
| K | 6、4、5 | 4、6、8 |
| T | 6、4、4 | 4、6、6 |
| D、F、S、Y 各 | 6、5、5 | 5、6、8 |

两上夹全六局在六表逐键相同，另三例为甲戌二、庚辰十二、癸巳二。丁亥十二 K/T 缺传，余表申酉戌，缺亥或夹全。表中计数限于三种操作定义，不把所有绕盘和透出情形归入其一。卷八另有甲子子亥戌，甲子二两上丑亥相隔两步，传越过亥到戌，不能用严格夹全式。
