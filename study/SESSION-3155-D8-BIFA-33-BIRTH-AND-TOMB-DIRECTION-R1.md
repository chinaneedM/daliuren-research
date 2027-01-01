# SESSION-3155　从生到墓与从墓到生，先看首末还是先看步长

2027-01-01 · D8 · [前篇](SESSION-3154-D8-BIFA-34-THANKS-AND-GRUDGE-R1.md) · [程序](research/birth-tomb-3155-r1.py) · [逐局记录](data/birth-tomb-3155-r1.json) · [单测](../tests/test_birth_tomb_3155.py)

**若三传相因，生到墓只可能第三、第九局，墓到生只可能第五、第十一局。** 但别责的辛丑十是六表一致的反例，不能拿局号代替首末。此处“难变易”按原文后段先难后易读。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L958-L977)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 53](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/53)。五行长生位为 s，墓位为 s+8。三传相因时末距初两步，故生墓要求 2d ≡ 8，即 d=4 或 10。墓生要求 2d ≡ 4，即 d=2 或 8。局号按 d=1−局号换算。若连带中传也指定，两个解中才能再选其一。

| 原举日局 | 三传 | 生墓方向 | 本支及座空态 |
|---|---|---|---|
| 乙未九 | 亥卯未 | 生墓 | 000 |
| 乙丑三 | 亥酉未 | 生墓 | 120 |
| 丙寅五 | 戌午寅 | 墓生 | 120 |
| 壬子十一 | 辰午申 | 墓生 | 200 |
| 壬寅十一 | 辰午申 | 墓生 | 120 |

五例六表同。乙未与乙丑首末同，中传相冲。壬子与壬寅三传同，初传座空与本空不同。

### 六表的例外很集中

土从申生，按 K/T/D/F/S/Y 次序，生墓 6、6、4、3、5、5，墓生各 10。取各表三传可读且合条件者，不补缺格。

- 辛丑十巳丑丑，六表同。[《直指》L8434、8436](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明题别责，干上及传中两见丑。巳为辛长生，丑为墓，首末符合，不能再套两次进三。
- K/T 辛丑、辛酉五为巳酉丑，支序走进四，而本局退四。D/F/S/Y 巳丑酉循盘，末已非墓。只看三合支集会漏掉这个分歧。
- 乙卯三 F 丑亥酉，其余亥酉未。乙卯九 S/Y 亥卯未，其余未亥卯。[《直指》乙卯九 L11215](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明说日墓发用，支持初未。不能把书中的乙未九据同属曲直移给所有乙卯九。

土改从寅，墓生仍各 10，名单却由戊寅、戊子十一换成戊寅、戊午五。生墓除 K 外各增戊戌、戊午九。故值相等不能证明两套长生法无别。

### 舍损就益中的“生干”

甲辰二干上丑、支上卯。卯害辰，又是甲刃，卯还在旬空。六表子亥戌，子亥水生木，戌土为财。[《直指》L8980、8990](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明确分出子亥之生和末戌财。“三传为生干”在此不能解成逐传皆生，更不能解成初生中、中生末。甲子四干上亥则是长生本空，月令死气另核。
