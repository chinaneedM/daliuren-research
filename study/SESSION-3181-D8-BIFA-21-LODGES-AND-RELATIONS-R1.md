# SESSION-3181　交车合财的五例，换到乙亥为何要查寄宫

2027-01-01 · D8 · [前篇](SESSION-3180-D8-BIFA-21-FUYIN-XING-HARM-AND-CHONG-R1.md) · [程序](research/wealth-leak-3181-r1.py) · [逐局记录](data/wealth-leak-3181-r1.json) · [单测](../tests/test_cross_3180.py)

**五个合财例可由两种位置完整找回。** 辛丑、辛巳、辛卯各取对面之财，壬申、癸未各取本位之财。两种都要求下位双方同时克所取之神。若把辛金一律换成寄宫戌土，前三例都会失去这一关系。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L584-L606)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 48](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/48)。先限五十五个严格交合日局。H 为干寄宫，G 为日干，B 为支，X、Y 为两上。下列双向要求两条关系同时成立。与[2675](SESSION-2675-D8-BIFA-CROSS-HARMONY-TEN-TYPES-AND-HOST-GUEST-TRANSMISSION-R1.md)的至少一方口径分开。

| 参照 | 双方克上神 | 双方生上神 | 双方受上克 |
|---|---:|---:|---:|
| 各自 G→X、B→Y | 2 | 5 | 2 |
| 交叉 G→Y、B→X | 3 | 4 | 2 |
| 各自 H→X、B→Y | 1 | 2 | 2 |
| 交叉 H→Y、B→X | 2 | 3 | 2 |

### 财与克都有明确的对照

辛巳三上申卯，辛克卯、巳克申。壬申七上巳寅，壬克巳、申克寅。[《直指》L3992、2042](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)分别引课经、精蕴称交车合财。辛丑十一子卯、辛卯一戌卯同第一种，癸未八午子同第二种。实际干支两列并集恰五局，不需天将或取传来筛选。

交叉双方受克只庚子八、庚戌六。庚子上丑巳，[《直指》L8230](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)点明子丑、巳申相合，却是丑克子、巳克庚。各自受克是辛未五、丙寅七，前者为明列自克。后者亥水克丙，申金克寅，另见本法末句。丙寅七干上亥本空，不能把受克与受克力量合为同一判断。

### 脱有一条不能略的异例

- 壬午五未寅、壬辰三酉寅，两方都生对方上神。戊辰九酉申，实际戊土、辰土同时生金，交叉各自都合。
- 丁卯十戌午、甲申十巳亥、庚寅十亥巳、乙未十一午酉，皆各自生本位上神。丁卯原录“戊丁”，取戌为丁上神的依据是卯合戌且未合午，字形保留。
- 乙亥三寅酉，乙不生酉。[《直指》L2687、2692](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)明确用亥水生寅木、辰土生酉金，后一条实用乙寄辰。由此才有交叉双脱。这个参照有明文，不能反推所有辛日合财也改用戌。
- 三种解释合看，还会多出戊午十一未申。戊生申、午生未。[《直指》L12004、12018](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)以未午、申巳定交合，另说申长生，暂不补授交车脱。

### 长生别于生克

取支上为干长生、干上为支长生，土生申得甲申十、庚寅十、戊申一、戊寅七，改寅则失两戊。甲申、庚寅仍各自双脱。故分类可以重叠。以上只说明哪些参照可以解释例文，不据有限例推定足以作断。
