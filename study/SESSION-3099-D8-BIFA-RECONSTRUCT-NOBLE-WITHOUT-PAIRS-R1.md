# SESSION-3099　不给十干预配贵人两支，卷十例文能恢复几位

2027-01-01 · D8 · [前篇](SESSION-3098-D8-BIFA-93-100-INDEPENDENT-CONTROL-R1.md) · [求交](research/noble-inverse-3099-r1.py) · [逐条候选和删项](data/noble-inverse-3099-r1.json) · [顺排复核](../tests/test_noble_inverse_3099.py)

**十干各分昼夜，二十位各可任取十二支，不限同干昼夜相异，不合并任何两干。所取 69 项条件交出一张表，与 A 逐位相同。** 只取九十一、九十二、九十六、一百四法的本次条件，仍有 18432 张。故[3095](SESSION-3095-D8-BIFA-96-VOID-NOBLE-PROFILES-R1.md)的唯一性依赖给定的无序对，这里另用前半卷正例补足。

### 如何反推

据[卷十固定录文](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt)，每项以起始行号、干、昼夜、天支、地支或顺逆、天将存档。旬空项末两字为容许集合。对天支 p 加地支 q，试贵人天支 g，其座为 g − p + q，十二支取余，坐亥至辰顺，坐巳至戌逆。将序固定贵蛇朱六勾青空白常玄阴后。由 g 到 p 的有向步数应等于所载将序号，贵人记零。只给顺逆时直接取该方向。另用对齐天、地两串后逐支铺将复算全部非旬空项。每项只管一个位置，故总解数是各位置剩余支数之积。

| 累加的条件 | 总解数 |
|---|---:|
| [96 昼夜空亡](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L1113-L1130)，句读取 3095 | 1,761,205,026,816 |
| [91 虎鬼](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L911-L918)，卯加未读己 | 764,411,904 |
| [92 寅申巳龙](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L944-L951) | 2,654,208 |
| [100 丙贵及癸蛇虎](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L1166-L1174)，只问将位 | 18,432 |
| [内战十一将](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L780-L795) | 768 |
| [墓虎、支鬼虎等](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L173-L200) | 16 |
| [太常入宅九项](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L447-L461) | 8 |
| [蛇朱](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L146-L147)、[甲辰夜虎](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L306-L308)、[乙酉夜蛇](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L467)、[庚午暮贵](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L569-L571) | 2 |
| [53 丙戌昼夜戌蛇](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L49-L55) | 1 |

“庚午”用第二盘午加未、暮贵临干申，故未加申，详[3066](SESSION-3066-D8-GENGWU-NIGHT-NOBLE-AND-THREE-ARCHES-R1.md)。[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)相应处有“临干本身”。壬寅、壬午返吟按支上取对支。第五十三法用天将乘蛇，地盘巳的蛇本位不重复计。见[1694](SESSION-1694-BINGXU-D5-DOUBLE-SNAKE-TOMB-CASE-R1.md)。

### 最短复核与反例

最终按甲至癸、先昼后夜为 **丑未、子申、亥酉、亥酉、丑未、子申、丑未、午寅、巳卯、巳卯**。逐位遍历条件子集，十七位各有单项能定，三位至少要两项。因此限于这批单位置条件，最少 23 项足够，不能说古书最少要写 23 句话。

| 位置 | 条件一 | 条件二 | 交集 |
|---|---|---|---|
| 丙夜 | 寅加巳龙，未或酉 | 戌加巳蛇，酉或亥 | 酉 |
| 戊昼 | 甲寅旬空，子或丑 | 申加巳龙，丑或卯 | 丑 |
| 辛夜 | 甲辰旬空，寅或卯 | 午加酉常，寅或戌 | 寅 |

丙夜若贵未，寅加巳时未坐戌，逆行五位恰到寅，申加巳也能见蛇。但戌加巳时未坐寅，顺行蛇在申，不能给戌蛇。这个假表会通过前八组，故末步确有区分力。

逐项删一，十项各使解数回到二，详数据 critical。整组删去 96、91 或 92 各余四解，单删 100 仍唯一。庚暮句若不许推临干、甲辰夜虎若另断，均须恢复歧义。有限选文有重复、校读及按需补例，不作盲测，不能推出所有卷次同法、古法唯一或真实日夜界线。未动排盘默认值。

复验 `python study/research/noble-inverse-3099-r1.py`，测试同前篇。
