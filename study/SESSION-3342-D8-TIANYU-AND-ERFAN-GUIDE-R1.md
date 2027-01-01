# SESSION-3342　卷七二烦、天祸、天狱的课例导读与独立复算

2027-01-01 · D8 · [前篇](SESSION-3341-D8-TIANYU-HOMES-R1.md) · [程序](research/tianyu-audit-3342-r1.py) · [逐局记录](data/tianyu-audit-3342-r1.json) · [单测](../tests/test_miji_3339.py)


前序 [3221](SESSION-3221-D8-BIFA-01-100-RESEARCH-GUIDE-R1.md)、[3238](SESSION-3238-D8-KEJING-CUIYAN-POSITION-GUIDE-R1.md)、[3255](SESSION-3255-D8-WULEI-AND-REFERENTS-GUIDE-R1.md)、[3272](SESSION-3272-D8-RESCUE-HARM-AND-CHART-GUIDE-R1.md)、[3301](SESSION-3301-D8-KEJING-ORDER-AND-POSITION-GUIDE-R1.md)、[3318](SESSION-3318-D8-SANJIAO-AND-CANOPY-GUIDE-R1.md)。D8 定向复读，未增共同顺读、版本准入或软件规则。

| 查什么 | 记录 | 目前可复核的判断 |
|---|---|---|
| 三交相连的天将组合与四季表 | [3319](SESSION-3319-D8-LIU-HOU-BAI-COUNTEREXAMPLES-R1.md)、[3320](SESSION-3320-D8-ERFAN-SEASONS-AND-DAY-LISTS-R1.md) | 同组天将不能独定课名。季节日名与上下支位须同检 |
| 月宿日期表 | [3321](SESSION-3321-D8-ERFAN-IMAGE-DATE-REPLAY-R1.md)、[3322](SESSION-3322-D8-ERFAN-ORDER-IMPOSSIBILITY-R1.md)、[3323](SESSION-3323-D8-ERFAN-CALENDAR-DAY-FILTER-R1.md)、[3324](SESSION-3324-D8-ERFAN-CHART-AND-INITIAL-R1.md) | 校后141项，139个不同月日。临仲、行年所临和发用分列 |
| 辛卯、四月巳时、己酉与庚戌 | [3325](SESSION-3325-D8-DUCHUAN-XINMAO-REVERSE-R1.md)、[3326](SESSION-3326-D8-DUCHUAN-XINMAO-CALENDAR-R1.md)、[3327](SESSION-3327-D8-DINGZHANG-HOURS-R1.md)、[3328](SESSION-3328-D8-DUCHUAN-OFFSET-R1.md)、[3329](SESSION-3329-D8-DINGZHANG-CALENDAR-R1.md)、[3330](SESSION-3330-D8-LODGE-JOINT-R1.md) | 辛卯可定盘未定句。合宫不等于合宿。正月柳与三月卯对井重留的要求相反 |
| 天祸 | [3331](SESSION-3331-D8-TIANHUO-DIRECTIONS-R1.md)、[3332](SESSION-3332-D8-TIANHUO-CHARTS-R1.md)、[3333](SESSION-3333-D8-TIANHUO-LAST-DAY-R1.md)、[3334](SESSION-3334-D8-TIANHUO-TERMS-R1.md)、[3335](SESSION-3335-D8-TIANHUO-ELEMENTS-R1.md) | 干相临有两向。乙酉不要求支同临。前日寄宫与该宫上神发用不同 |
| 天狱图与异读 | [3336](SESSION-3336-D8-TIANYU-LESSONS-R1.md)、[3337](SESSION-3337-D8-TIANYU-JIASHEN-R1.md)、[3338](SESSION-3338-D8-TIANYU-SEASONS-R1.md)、[3339](SESSION-3339-D8-MIJI-BIYONG-R1.md) | 秋乙丑的死气须容时令读法。《秘笈》卷一反对首贼直取，卷二文字层甲申仍待原叶 |
| 丘、墓、孟仲季 | [3340](SESSION-3340-D8-TIANYU-HILLS-R1.md)、[3341](SESSION-3341-D8-TIANYU-HOMES-R1.md) | 逐月三丘与五墓相冲，春乙酉的丘指未。不能将乙日三处的亲属关系照抄到十干 |

### 独立复算到哪一步

本篇程序不用前述排盘函数。按日序同取十干十二支，直接旋转地盘字符串，与固定天盘逐位配对。以逆字典求各天支落位。另写四季死囚支表、下克上支表及三合支组。用3331、3338、3341数据作逐键对照，S 三传为共享录入，未独立校出六表原叶。

- 720日局中，今昨干、支相临任一方向命中192键，四个布尔值逐一相同。这里只算结构，没有给每一天贴四立标签。
- 辰坐生旺墓三位共180键，分别再验座、仇、时令。四季计数94、107、103，墓初且受下克6、0、0。六项均在生位，见结果文件。
- 已构成反例的只撤销相应强读法。文义分歧、真实月躔、现代同形日和预测效验保持分开。

下一题卷七天寇。[卷一歌](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L686)的分至前日、[卷七](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_007.txt#L821-L884)的分至日、离辰和另日占时须分开核。先从癸卯及丁酉题反查，再问二月初二与初五是否必须同日。
