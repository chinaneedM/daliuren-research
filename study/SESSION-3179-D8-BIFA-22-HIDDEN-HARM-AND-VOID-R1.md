# SESSION-3179　上合下合的返吟五局，正好交车相害

2027-01-01 · D8 · [前篇](SESSION-3178-D8-BIFA-22-FOUR-EDGES-AND-TWO-MEETINGS-R1.md) · [程序](research/mirror-union-3179-r1.py) · [逐局记录](data/mirror-union-3179-r1.json) · [单测](../tests/test_ends_3176.py)

**卷九题首列五日伏吟，另五个返吟也有逐日文字可核。** 返吟保留上下两对合，但把两条交叉线从合变害。因而“上下皆合”和“交车相害”可在同一盘同一段话里成立。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L624-L656)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 48](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/48)。接[2674](SESSION-2674-D8-BIFA-CROSS-HARMONY-AND-INNER-OUTER-RELATIONS-R1.md)所列五个几何延伸，以下逐局对[《直指》](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)电子页原文栏，不把白话、引文与主文混成三份证据。

| 七局 | 下位、上位 | 明说何事 |
|---|---|---|
| 乙酉 | 辰酉、戌卯 | L4991 引毕法作上下交合两心齐，L4981 论三辛。未据引句定交害。 |
| 丙申 | 巳申、亥寅 | L7352 解说上下合，巳寅、亥申交害。 |
| 戊申 | 巳申、亥寅 | L9964 直接并说上下合与交车害。 |
| 辛卯 | 戌卯、辰酉 | L6241 先说辰卯、酉戌相害，再说上下各合。 |
| 壬寅 | 亥寅、巳申 | L8575 两组上下面合、两组交叉相害分列。 |

### 同一算式中分开三对关系

H 为干寄，B 为支，s=H+B。下位看 s，两上看 s+2d，交互两对都看 s+d。子为零，合取 1，害取 7，均模十二。只在下位已经合或害时查上位也属其一。

| 下位 | 两上 | 局号 | 交互 | 局数 |
|---|---|---|---|---:|
| 合 | 合 | 一、七 | 一合、七害 | 10 |
| 害 | 害 | 一、七 | 一害、七合 | 10 |
| 害 | 合 | 四、十 | 均非合害 | 10 |
| 合 | 害 | 四、十 | 均非合害 | 10 |

于是辛酉、乙卯、丙寅、戊寅、壬申五日若要交互合又上下各害，只能七局。若只说上下害，一局也可以。这给下一条校“伏吟”提供两种不同的可检验读法。

### “外好里槎芽”是否一定合空害实

十局上合下害中，两上本空仅乙卯四、辛酉十。皆丑子，地座不空。[《直指》L11148、12685、12691](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)逐一说到合空与害实。两局各换相差六的另一局，上换未午，空码都成 00，仍是上合下害。

壬申十上寅亥，亥本空且为干寄，寅坐亥空，码 21。[《直指》L2106](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)仍引课经称外好里槎芽。因此不能把两上都旬空列为必要条件。壬申四上申巳码 20，L1964 也提申坐空。丙寅十、戊寅十分见 L722、725、3369，分别论夜将、虚生与支马干禄，未据结构替文献补授格名。此处码仅记天支与其地座，不另将地盘本身算一爻。
