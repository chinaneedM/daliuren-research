# SESSION-3270　“度四”要从哪一支起数，哪一局三法都一样

2027-01-01 · D8 · [前篇](SESSION-3269-D8-JIAZI-JIACHEN-CHART-IDENTITY-R1.md) · [程序](research/count-four-3270-r1.py) · [逐局记录](data/count-four-3270-r1.json) · [单测](../tests/test_closed_transfer_3268.py)


[四库卷六 L748–824](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_006.txt#L748-L824) · [同卷观月经 L833–869](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_006.txt#L833-L869) · 《集成》480 册 [100 面](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/100)、[101 面](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/101) · [《大六壬课经集》卷二 L1315–1484](https://www.shidianguji.com/book/NA09040/chapter/1m5wvr8t4mcdi)

卷六 L765–770 分列甲戌、甲辰与其余四甲。L834–843 六对首尾按旬列出。L849–855 甲子日另见天罡、大吉。三段若都读成日名决定阴神，甲子便出现酉、丑两解。应把起数处连同运算一并记录。

令 h 为旬首，y 为玄武所乘天盘支，d 为月将减占时。三种可检验的结果为

- T 取旬尾，等于 h+9。
- D 从玄武所乘处连本位逆数四，等于 y−3。
- U 取该支本位上神，等于 y+d。

子起零，均模十二。T=D 当且仅当 h=y。D=U 当且仅当 d=9，即第四局。T=U 当且仅当 y+d=h+9。后一等式只要求落点相同，无须玄武乘首。

| 六甲十二局，各分昼夜 | 项数 | 示例 |
|---|---:|---|
| 三者不同 | 100 | 甲子五，酉、丑、子 |
| 只 D=T | 22 | 甲辰五，丑、丑、子 |
| 只 D=U | 10 | 甲子四，酉、未、未 |
| 只 T=U | 10 | 甲子二，酉、未、酉 |
| 三者皆同 | 2 | 甲戌四昼、夜，均未 |

逐项数据顺序为 h、y、T、D、U。分组数码从左到右依次表示 D=T、D=U、T=U。这里不用三传，所以不因异传丢失投影。

按本次 A 表，甲日丑、未两贵相对，顺逆也相反。玄武离贵三位，昼夜在同一天盘支相遇，只得辰或戌。甲戌在一至四、十一、十二局能令玄武乘首，甲辰在五至十局能令玄武乘首，各六局。其余四甲无一。故“甲戌甲辰”给出可成立的日组，仍须看局。甲戌四即使三法全合也无法判哪法先行，甲子五反而更有判别力。
