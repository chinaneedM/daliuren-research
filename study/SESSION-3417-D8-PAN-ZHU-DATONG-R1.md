# SESSION-3417　天心与盘珠三例回到明代，两个丑月各取何将

2027-01-01 · D8 · [前篇](SESSION-3416-D8-PAN-ZHU-RETURN-R1.md) · [程序](research/pan-zhu-datong-3417-r1.py) · [逐局记录](data/pan-zhu-datong-3417-r1.json) · [单测](../tests/test_panzhu_3415.py)


[卷八盘珠](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_008.txt#L339-L377) · [《直指》原文栏](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/) · [《粹言》四建原文 L1318、1322](https://libokang.com/zh-hans/classics/liuren/essential-words-on-liuren/) · [3284](SESSION-3284-D8-FOUR-BUILDS-CONTRADICTION-R1.md)、[3285](SESSION-3285-D8-TIANXIN-LESSONS-AND-UPPERS-R1.md)、[3287](SESSION-3287-D8-TIANXIN-MONTH-CONSTRAINT-R1.md)、[3288](SESSION-3288-D8-TIANXIN-CALENDAR-CONTROLS-R1.md)、[3406](SESSION-3406-D8-GUIMU-DATONG-R1.md)、[3407](SESSION-3407-D8-GUIMU-SHILU-R1.md)

3288 以现代日期检验三例。这里把时间表换为 3406 按李勇论文所复算的平气。仍用节起月建，中气起将，延伸格里历。只是把三个输入放进同一历法试验窗，不预设所引课文都写于明代。

### 先固定年干支，再筛日与时

1368–1644 年内，丑月取公历一月前后，岁干支取前一年的立春年。申月取本年。三例各有五个待查年。以冬至为第零气，分别选小寒至大寒、大寒至立春、处暑至白露。先以一月十五、八月三十一为参照定位本年交气，再查最近的指定日干支，以避免把相邻六十日的交气错接到本月。程序同时查巳、丑、酉三个时段的起止。

| 四建输入 | 满足整个时段的日期 | 以大统历计，窗口两端距当日零时的日数 | 所用将 |
|---|---|---|---|
| 己巳年丁丑月癸酉日巳时 | 1450-01-19 | −12.739 至 +2.479 | 丑 |
| 庚戌年丑月甲子日丑时 | 1491-02-04 | −13.578 至 +1.640 | 子 |
| 甲子年壬申月乙巳日酉时 | 1504-09-05 | −13.368 至 +1.851 | 巳 |

两套岁实算法各自筛得相同三天。首例小寒后仍取前一中气所换的丑将，第二例已过大寒换子。第三例处暑后巳将。乙巳五四上缺巳的结论仍在，不能用历日可行去消除取位矛盾。

### 用实录卷首校朔

* [英宗卷186附录第四](https://www.shidianguji.com/zh/mid-page/7395681287480033331)正统十四年十二月丁未朔，癸酉为廿七。
* [孝宗卷46](https://www.shidianguji.com/zh/book/LS0026/chapter/1k6to0r9sq90a)弘治三年十二月戊申朔，甲子为十七。
* [孝宗卷214](https://www.shidianguji.com/zh/book/LS0026/chapter/1k6to4tti9vyh)弘治十七年七月己丑朔，乙巳为十七。

这三天同时兼容所列月份的朔望月与节月读法。它们不能替两种月界分胜负。首例与末例的年干起月也相合，己年丙寅起，十二月丁丑，甲年丙寅起，七月壬申。

### 差不到一日仍不能合

[世宗卷368](https://www.shidianguji.com/book/LS0026/chapter/1k6toihxylau3)嘉靖二十九年十二月庚申朔。1551-01-21 亦合庚戌岁、丑月、甲子日，为十二月初五。但大统历大寒距当日零时约 0.972 日，丑时未到，授时消长法也未到。仅比较民日会放进这个反例。可见要验证某个时将组合，需把日内相对位置算完。三个通过的控制日期均不能据以认定原占年份。
