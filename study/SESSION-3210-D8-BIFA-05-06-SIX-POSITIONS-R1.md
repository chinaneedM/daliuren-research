# SESSION-3210　五阴、五阳究竟缺哪一支，为什么不能先把寄宫算进去

2027-01-01 · D8 · [前篇](SESSION-3209-D8-BIFA-07-HOLD-OR-LEAVE-R1.md) · [程序](research/six-positions-3210-r1.py) · [逐局记录](data/six-positions-3210-r1.json) · [单测](../tests/test_salary_self_3209.py)


**三个癸日示例都缺丑。丑恰是癸寄宫，一开头就把寄宫也算上，原列五阴会全部变成六阴。** 本文分开记录四上和三传全同阴阳、其中实际有几种支、加进干寄宫与日支后会有几种。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L192-L225)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 43](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/43)。A 布将，K T D F S Y 独立按表复算，未知三传不推补。与[3111 五贵六贵](SESSION-3111-D8-BIFA-44-CUIYAN-FIVE-AND-SIX-NOBLES-R1.md)不同，那里能按出现次数，这里须检验去重。

| 表 | 阳全同／恰五种／六种 | 阴全同／恰五种／六种 |
|---|---|---|
| K | 56／17／3 | 94／35／4 |
| T | 56／18／3 | 85／30／4 |
| D | 56／18／3 | 95／35／4 |
| F | 60／19／3 | 92／37／2 |
| S | 60／20／2 | 94／35／4 |
| Y | 60／20／2 | 93／34／4 |

庚子十一戌子寅辰、辰午申，六阳齐，传码 120。己卯十一酉亥巳未、亥丑卯，六阴齐，传码 200。[《直指》L3636、3640](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)逐支列六阴。己亥若依四库干上巳取三局也齐；[1796](SESSION-1796-JIHAI-D2-SHEHAI-AND-FIVE-YIN-DOMAIN-R1.md)酉临干十一局是另一局，缺未。《集成》录作干上己，勿用来混并。

甲午三在 K T D F 作戌申午，四上子戌辰寅，六阳齐。S Y 寅子戌，只有四种。[《直指》L6844、6854](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)取申虎入传、悖戾，支持前读。甲戌三 K T 午寅辰、其余午辰寅，均齐六阳，故六阳数不能校定先后。参[1584](SESSION-1584-JIAXU-D10-SHEHAI-SIX-YANG-R1.md)。

### 缺位为何总回到起点

将同一阴阳的六支压成六位。两起点为干寄宫与日支，四上是从各起点走一步、两步。初取四上之一，中末仍按同一步长走。若共占五位，唯一缺位的下一位必已占（步长零不可能占五位）。哪条链覆盖了下一位？若在链内，前一位也应被覆盖，矛盾。因此下一位必为某条链的首位，且其前驱未计。初传已在四上，故此前驱只能是两起点之一。

独立穷举两起点、六步长、四初位 864 种带位置组合。五位 240，反例零，满六 24。实际五位中仅 K 甲戌十一缺申，起点寅戌。查得辰午戌，末不循进二。另五表辰午申，缺戌。保留异文。若议年命填缺，须分别记录缺的天盘支和其地座，未给年命不自行补足。
