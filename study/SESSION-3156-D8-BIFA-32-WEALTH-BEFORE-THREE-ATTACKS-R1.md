# SESSION-3156　三传内战为何集中在八局，求财递克从谁起

2027-01-01 · D8 · [前篇](SESSION-3155-D8-BIFA-33-BIRTH-AND-TOMB-DIRECTION-R1.md) · [程序](research/wealth-entry-3156-r1.py) · [逐局记录](data/wealth-entry-3156-r1.json) · [单测](../tests/test_birth_tomb_3155.py)

**“三传俱下贼上”对普通相因课有很强的步长约束。** 仅凭初克中、中克末还不够。反过来，哪怕再加日干克初，也可能是伏吟，三座没有一个克上。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L929-L957)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 53](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/53)。接[2664](SESSION-2664-D8-TRANSMISSION-CONTROL-CHAINS-AND-ENDPOINT-SCOPE-R1.md)及[2670](SESSION-2670-D8-BIFA-WEALTH-CHAIN-ANCHORS-AND-INNER-WAR-SCOPE-R1.md)，把旧位移五的定向结果扩至六张全表并检验其他步长。

### 先不看任何日干

令 a 是初传的座，d 为盘的位移。若三传相因，则三个座上依次为 a+d、a+2d、a+3d。三下克上等价于从 a 起连续三条克边。枚举十二座、十二步，各步长固定，只有

| a 至末 | 克序 | d |
|---|---|---|
| 酉寅未子 | 金木土水 | 5 |
| 寅未子巳 | 木土水火 | 5 |

两行是同一段酉寅未子巳的相邻窗口。再进五到戌，巳生戌，不能再克。逆推酉前为辰，辰生酉，也接不上。全部六表逐传查真实地座，包括未假设相因的课，命中仍全在此二列。

| 表 | 初克中克末 | 末克中克初 | 正向再克干 | 逆向再克干 | 三传各座克上 | 再加干支各克上 |
|---|---:|---:|---:|---:|---:|---:|
| K | 31 | 19 | 9 | 5 | 13 | 3 |
| T、D 各 | 32 | 15 | 9 | 5 | 14 | 3 |
| F | 30 | 19 | 8 | 5 | 12 | 1 |
| S、Y 各 | 31 | 19 | 9 | 5 | 13 | 3 |

最后一列 F 只己酉八，癸酉八首缺、辛酉八缺。余五表此三日均合。戊辰八虽寅未子，干支两位不合，仍依第三十二法单列。多表非独立票数。

### 财的三个参照

- 日干→初→中→末连续克，六表均是庚辰八寅未子、乙酉八未子巳、乙亥一辰亥巳。乙亥伏吟各支自坐，座克为零。[《直指》庚辰八 L3838](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明记日克初，另论初财坐空。乙亥一 L2666 另论末助初财，不能替它添加同一格名。
- 干上→初→中→末连续克，五表另有乙丑、乙亥、乙巳、乙卯、辛酉八，F 前四。仅四乙以鬼起。乙丑干上酉克寅，[《直指》L460](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明说干上克初，正能解释原例。辛酉干上卯本身是财，非鬼。
- “总为财”不能一概指三传各自为日财，若三传皆同一五行，初中根本不能相克。再看合局为财，见后篇。
