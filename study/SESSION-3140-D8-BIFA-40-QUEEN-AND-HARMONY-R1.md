# SESSION-3140　后合的两种次序与丁卯多出的一例

2027-01-01 · D8 · [前篇](SESSION-3139-D8-BIFA-39-WARRIOR-SEAT-AND-RELIEF-R1.md) · [程序](research/matched-generals-3140-r1.py) · [逐局记录](data/matched-generals-3140-r1.json) · [单测](../tests/test_hour_net_3138.py)

**丁卯八局，干上子、支上申。夜合后，昼后合。** 卷九明确列夜，不能由此排除昼。全域只这一局在昼夜都合，且两个天将换位。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L1197-L1206)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 56](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/56)。篇题在[卷首](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L32)作媒，卷九正文题字作谋，文内又有媒伐。按天后、六合二将同时在干支两上求解，先不限制孰干孰支，后核原例所注次序。空态只记这两个位置。

| 丁卯局 | 干支上 | 时段 | 干支将 | 空态 |
|---|---|---|---|---|
| 六 | 寅戌 | 昼 | 六合、天后 | 01 |
| 八 | 子申 | 夜 | 六合、天后 | 00 |
| 八 | 子申 | 昼 | 天后、六合 | 00 |
| 十 | 戌午 | 夜 | 天后、六合 | 10 |

丁卯甲子旬空戌亥。原列三个时段各能复原，在六、十两局戌所处一侧正好互调。[《直指》丁卯八 L961](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)既引后合题，又明书昼六合乘申临卯，独立支持原列时段之外的昼例。兼合[申临卯](SESSION-3129-D8-BIFA-67-MONTH-AND-TWO-SEATS-R1.md)，两题所取位置可重叠。

## 先推必要条件

贵人起零，六合第三、天后第十一。两将相差八位，反向四位，不论顺逆，日支和干寄宫只能相差正负四。这正是[3134](SESSION-3134-D8-BIFA-72-PAIR-AND-SEASON-R1.md)的十个丧吊候选日，但给定贵表后还须检验能否走到。A 表只有甲午、甲戌、丁卯、丁亥、己卯、己亥、庚辰、癸巳八日命中；庚子、癸酉未中。共 21 局、22 个时段，神座全实十个时段。

两支若相差四或八，奇偶必同，而支六合要求一奇一偶。故这些盘的两上神不可能彼此支合，程序也为零。不能把上一段玄武的子丑六合搬来认后合。男女行年是另加的输入，不能据课名推断当事人行为。
