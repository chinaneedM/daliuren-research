# SESSION-3142　三传若等步，旬内能有哪几种干奇

2027-01-01 · D8 · [前篇](SESSION-3141-D8-BIFA-41-LU-AND-HORSE-ORDER-R1.md) · [程序](research/triple-progression-3142-r1.py) · [逐局记录](data/triple-progression-3142-r1.json) · [单测](../tests/test_stem_routes_3142.py)

**旬内甲戊庚不但不能成三合，在任何等步三传中都不可能全见。** 但这不能排除五子元建，也不能把非等步课当作抄错。沿[2889](SESSION-2889-D8-CUIYAN-THREE-WONDERS-AND-LEDGERS-R1.md)的“全见”读法，次序另记。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L1212-L1227)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 56](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/56)。接[2891](SESSION-2891-D8-WONDERS-SINGLE-WINDOW-COUNTEREXAMPLES-R1.md)的单旬三合反例。按初中末连续两次取天盘上神才有等步前提。脚本还单列“符合本局位移”，防止三支恰好等步却走的不是本局。

### 与旬首、来时无关的证明

把旬首移到零，旬空两位不给干。三支在十二支圆上为 a、b、c，若两步相同，则 2b ≡ a+c (mod 12)。反过来取 d=b−a 即可走通。

| 全见 | 候选中项 b | 2b−a−c 的余数 |
|---|---|---|
| 甲戊庚 | 0、4、6 | 2、2、8 |
| 乙丙丁 | 1、2、3 | 9、0、3 |

故旬遁只有丙居中、相邻正退两种。把旬首转回原处，己卯二属甲戌旬，丑子亥即丁丙乙。不能从此断言一切课都必须丙居中。韩藏表戊辰二作卯丑寅，旬干丁乙丙，三干全而不合本局退一，另表作卯寅丑。

### 换成固定五子表

子起干随日干定，按子为零，日干序 g 自甲为零，支序 z 的干为 (2g+z) mod 10。对每个子起干枚举十二起点及十二步长，含伏反。旬表另以甲子为代表。不是拿六表已有传序当全集。

| 日干 | 乙丙丁顺序所在，另可倒读 | 甲戊庚全见的支集 |
|---|---|---|
| 甲己 | 丑寅卯 | 无 |
| 乙庚 | 酉戌亥 | 无 |
| 丙辛 | 未申酉 | 寅午戌 |
| 丁壬 | 巳午未 | 申子辰 |
| 戊癸 | 卯辰巳 | 无 |

两个三合组均可任排六序，步为四或八。三传若非此式，先问中末怎样取。六表都有己丑十午戌辰，初中进四，中末相冲，本局进三，两步都不是径取上神。仍能配庚甲戊。[《直指》己丑十 L5923、5927](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明言昴星，且列甲戌、戊辰、庚午。该句按干名举支，不能据此把初传改成戌。反面，K 六甲十一辰午戌也可配戊庚甲，却要保留同题一列、末字有异的限制。条件吻合不足以定底本。
