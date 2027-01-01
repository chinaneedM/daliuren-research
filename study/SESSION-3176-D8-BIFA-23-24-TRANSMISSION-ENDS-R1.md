# SESSION-3176　支传干与干传支，哪些首末能从步长反推

2027-01-01 · D8 · [前篇](SESSION-3175-D8-BIFA-25-STATION-AND-TWO-TARGETS-R1.md) · [程序](research/transmission-ends-3176-r1.py) · [逐局记录](data/transmission-ends-3176-r1.json) · [单测](../tests/test_ends_3176.py)

**先定两个位置，再查首末。** 六张表共同有九局只能由支传干，七局只能由干传支。另三局两上同支，两个方向的等式同时成立，这时用地支值辨不出主客。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L666-L678)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 49](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/49)。承[2675](SESSION-2675-D8-BIFA-CROSS-HARMONY-TEN-TYPES-AND-HOST-GUEST-TRANSMISSION-R1.md)，其 713 个确定值加七处候选是研究代理，和六张录表分开。该篇 D 表示位移，本篇以一至十二记局号 j，位移 d=1−j。表有缺字或非三支则不补。分母及表的亲缘限制见[3064](SESSION-3064-D8-SIX-TABLES-AND-THREE-PUNISHMENT-ORDER-R1.md)。

### 什么可以先排除

令 H 为干寄、B 为日支，干上 X=H+d，支上 Y=B+d。若三传按一步一步加 d，则初传到末传差 2d。支传干须 2d=H−B，干传支须 2d=B−H，均模十二。H 与 B 不同奇偶的三十日无解，同奇偶的三十日各两解，相差六局。两式同时可行，须 H=B 或相冲，各五日，各日两局，共二十局。两式各自独有四十局。**两向都能从步长设想，不等于一条三传能同时满足两个方向。** 相冲的两上还差六支，谁先发用仍有区别。

### 叠上实际传序

| 表 | 仅支到干 | 仅干到支 | 两式同值 |
|---|---:|---:|---:|
| K | 10 | 12 | 3 |
| T | 9 | 10 | 3 |
| D | 10 | 11 | 3 |
| F | 10 | 13 | 3 |
| S、Y 各 | 10 | 14 | 3 |

重合只癸丑七未丑未、庚申七寅申寅、己未十一酉酉酉。S 的两列独向分别只有七、九局按等步传。另有七局伏吟循刑等路径和己巳十二申申午。若把等步式当前置硬条件会漏掉这八个方向可辨的例子。己巳十二又是各表中唯一严格交车同时有传向者，两上申午，申合巳、午合未。[《直指》L1532](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)以昴星并见两申解，不改写为申酉戌。

### 传表改变方向名单的三条路径

- 庚辰三两上午寅。K/T/D/F 午辰寅入干传支。S/Y 寅子戌两式都不入。[《直指》L3728、3742](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)直接明说自干传支，明列午辰寅。以此书取向支持前组。
- 甲干十一局 K 共题辰午戌，在甲申两上辰戌时入干传支。另五表辰午申，换成甲午两上辰申时才入。两日对调，计数看不出来。[3088](SESSION-3088-D8-BIFA-91-HORSE-TIGER-AND-VOID-R1.md)的甲寅末申图可交叉检查共题。
- 丁卯九、己卯九都是两上亥未。S/Y 亥卯未入干传支，K/T/D 未亥卯不入。F 丁卯残首，己卯取未亥卯。三支合木相同，旋转次序仍会改判。以上是表内关系，未由此推断真实人际意图。
