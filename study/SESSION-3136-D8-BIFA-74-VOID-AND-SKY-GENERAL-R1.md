# SESSION-3136　“空空如也”的四种位置及二十二局的逆证

2027-01-01 · D8 · [前篇](SESSION-3135-D8-BIFA-73-DOUBLE-ATTACK-AND-RETREAT-R1.md) · [程序](research/four-void-3136-r1.py) · [逐局记录](data/four-void-3136-r1.json) · [单测](../tests/test_mourning_pair_3134.py)

**四课全空有二十二局，若只认四个上神都旬空，仅余两局，反而漏掉全部四个原例。** 把神空、坐空分开，就能从两枚空支逆推出名单，完全不必知道三传。

[四库卷十](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L494-L508)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)、[集成页 63](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/63)。依[3132](SESSION-3132-D8-BIFA-70-THIRD-AND-FOURTH-LESSONS-R1.md)本支空记 1、地座空记 2、兼有记 3。天将天空另列，不自动加到空态码。

### 先证四课

设空支集 V 为旬尾后的连续两支，地盘干寄宫 H、日支 B，位移 d。上神为 H+d、H+2d、B+d、B+2d。日支必不空，故第三课要空只能 B+d 属 V，第四课随即坐空。干侧分两路。

1. H+d 属 V，第一课本空，第二课坐空。因两空相邻，H 与 B 同位或相邻。五个同位日各两解，十个相邻日各一解，共二十。
2. H+d 不在 V，则 H 和 H+2d 都须在 V。二者差偶数，连续两支中只能相同。故 d 只能零或六，零与前提冲突，只余返吟。逐日查 H 空且 B+6 空，得戊戌七、己丑七。

[独立 JS](research/void-inverse-3136-r1.mjs)逐日只试两种第三上神，得 [22 局](data/void-inverse-3136-r1.json)，与正排逐键四字全同。四上神全不重者 11 局，四上神本身皆空者只有甲寅二和癸丑十二。乙巳三寅子卯丑、丙午四寅亥卯子、戊辰七亥巳戌辰皆 1212，戊戌七亥巳辰戌为 2112。原例一并命中。

### 三传另查

| 表 | 三支可读 | 三位本支全空 | 含坐空的全空 | 三合两空余位乘天空，计时段 |
|---|---:|---:|---:|---:|
| K | 700 | 0 | 28 | 6 |
| T | 632 | 0 | 26 | 4 |
| D | 710 | 0 | 28 | 6 |
| F | 711 | 0 | 28 | 5 |
| S、Y 各 | 720 | 0 | 28 | 6 |

S 的二十八局中十六返吟、十局进退一、辛未四与十各一。六表并集三十局。K 比 S 少缺格丁丑十二而多乙巳七，D 少缺格乙丑七而多庚戌二。D 的庚戌二卯寅丑与其他表午巳辰不同。F 与 S 名单同，但两戊返吟前者巳亥巳、后者亥巳亥；参[2808](SESSION-2808-D8-WU-CHEN-WU-XU-RETURNING-AND-VOID-R1.md)图与钤解互校，不能靠总数定先后。

各表与四课全空交集一致，仅两戊返吟和癸丑十二。[《直指》癸丑十二 L10906、10916](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)本局亦引本题，寅卯辰中辰土为坐卯空。甲寅二四课本空仍未入交集。

S 中三合三字齐、两位置空的 47 局，再限唯一实位所乘天空，得丁卯五夜、丙子九昼、丁丑九昼、丁亥九夜、壬子九昼、癸亥九夜。三合三支隔四，不能有两个相邻旬空支同入，故该条“两传空亡”若要求两支本空，必无一解。例丙子九酉丑巳，120，昼朱阴空，只有巳用天空补足。此项不并入前三位全空的计数。

复验 `node study/research/void-inverse-3136-r1.mjs` 及 `python -m unittest discover -s tests -p 'test_mourning_pair_3134.py'`。
