# SESSION-3079　“皆如前说”能否包括日辰两课

2027-01-01 · D8 · [前篇](SESSION-3078-D8-BIFA-85-86-JIA-REN-GUI-CONTROLS-R1.md) · [程序](research/five-war-3079-r1.py) · [六表逐键](data/five-war-3079-r1.json) · [测试](../tests/test_five_war_3079.py)

**癸酉、己酉、辛酉八局五处都合。戊辰八局只合三传。** 即使换取传表，也不能改变戊与戌同土、辰土生酉金这两处。保留戊辰原字，将“如前”的适用范围标作存疑。

[卷十 45a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L799-L806)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)及[《集成》480 册页 67 中下栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/67)均以支干三传为定义，末列戊辰寅加酉。承[2659](SESSION-2659-D8-BIFA-CLAMP-FULL-STRUCTURAL-DOMAIN-AND-WAR-BOUNDARIES-R1.md)，本格只比下与上，不调用天将内战。下表每列左为下，右为上，依次检查前者是否克后者。五位是五个角色，可能重复同一条边。

| 八局 | 干 | 支 | 初 | 中 | 末 | 成立位 |
|---|---|---|---|---|---|---|
| 癸酉 | 癸午 | 酉寅 | 寅未 | 未子 | 子巳 | 11111 |
| 己酉 | 己子 | 酉寅 | 寅未 | 未子 | 子巳 | 11111 |
| 辛酉 | 辛卯 | 酉寅 | 寅未 | 未子 | 子巳 | 11111 |
| 戊辰 | 戊戌 | 辰酉 | 酉寅 | 寅未 | 未子 | 00111 |
| 丁酉对照 | 丁子 | 酉寅 | 寅未 | 未子 | 子巳 | 01111 |

癸酉见[481 册页 72 中栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/72)及[1579](SESSION-1579-GUIYOU-D6-D5-CONDITIONAL-FORTUNE-R1.md)。戊辰见[同册页 58 中栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/58)，八局重审、三传可对读，干上字形另据[1535 残图](SESSION-1535-WUCHEN-D5-RECIPROCAL-HARM-IMAGE-R1.md)与巳上推五支核对。四课上／下为戌戊、卯戌、酉辰、寅酉，第四课下贼就是初传的酉克寅。第二课卯木克戌土方向相反。若将最后三位的连续关系前移一格，恰与三酉的支、初、中相同。这可解释例子为何相近，不能证明编者用意。

## 绕开取用法反推必要条件

设上盘每步加 d，连续三传连同初传之座为 u、u+d、u+2d、u+3d（模十二）。另写五对相克与干寄支，不调原克表，枚举 144 组，三边连克只得 d=5 的酉寅未子、寅未子巳。再加干支两课，只余甲子、甲寅、己未、己酉、辛未、辛酉、癸未、癸酉八日，各有两个尚未取用的可能。故即便知道五处关系也推不出唯一日或唯一传。

回查[大全三表](SESSION-2852-D8-DAQUAN-CHARTS-R1.md) K/T/D、[粹言](SESSION-2851-D8-CUIYAN-FULL-R1.md) F、[探原](SESSION-2847-D8-TANYUAN-FULL-TABLE-R1.md) S/Y，逐传独立逆推座位，含不连续取传。依序可读 700、632、710、711、720、720 键，后三位全合各 13、14、14、12、13、13 键，其中不连续者均为零。五位全合在 K/T/D/S/Y 均仅上述三酉，F 只可确证己酉，辛酉、癸酉残缺。六表沿用已有转录，不作六个独立版本计票。

以干寄支替代日干重算，六表都只得丁酉、己酉。丁寄未土克子，丁火却受子克。癸寄丑、辛寄戌均土，不能分别克午、卯。原文明说癸水克午，足以淘汰这项替换。仅研究课式，不取断语作经验结论。

复算 `python study/research/five-war-3079-r1.py`。续查相同日名下“坐”与“乘”是否可互换。
