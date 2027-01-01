# SESSION-3346　天寇题日放进现代历表，能复现几层

2027-01-01 · D8 · [前篇](SESSION-3345-D8-TIANKOU-LODGE-CONSTRAINTS-R1.md) · [程序](research/tiankou-calendar-3346-r1.py) · [逐局记录](data/tiankou-calendar-3346-r1.json) · [单测](../tests/test_tiankou_3343.py)


[3334](SESSION-3334-D8-TIANHUO-TERMS-R1.md)、[3343](SESSION-3343-D8-TIANKOU-PLATES-R1.md)、[3344](SESSION-3344-D8-TIANKOU-SEPARATION-DATES-R1.md)、[3345](SESSION-3345-D8-TIANKOU-LODGE-CONSTRAINTS-R1.md)

取1901–2100年三月19至22日、九月22至24日共1400个公历民日。以儒略日与公历甲子日差两路筛三月丁卯、癸卯及九月丁酉。先用运行环境中文历法格式器作旁查，再按香港天文台39张公农历表逐个核候选日的月日和春分秋分，不用运行环境结果覆盖表值。数据附每行来源。2071年九月24日为闰八月初一，单列不推起宿。

| 题 | 合干支 | 又合节气民日 | 所见农历日 | 再加题限 |
|---|---:|---:|---|---|
| 二月初二丁卯春分 | 14 | 3 | 1918初九、1998廿三、2021初八 | 无初二 |
| 八月初五丁酉秋分 | 10 | 2 | 1911初三、2014三十 | 无初五 |
| 癸卯春分，月宿在辰 | 15 | 4 | 1902十二、1982廿六、2005十一、2085廿五 | 三种口诀均未到辰 |

节日同名日回查 [1902](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/1902.pdf)、[1911](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/1911.pdf)、[1918](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/1918.pdf)、[1982](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/1982.pdf)、[1998](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/1998.pdf)、[2005](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2005.pdf)、[2014](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2014.pdf)、[2021](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2021.pdf)、[2085](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2085.pdf)。另两个容易混淆的近例见[2067](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2067.pdf)与[2071](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2071.pdf)。

1911年秋分丁酉，若依题辰将酉时，初三氐卯仍能临申，盘位和三传一样，却不是初五房。2067年三月十九丁卯恰是二月初五，春分却在次日。既不能把占日初五和节日初二合并，也不能因现代某年有初五丁卯就说题已复现。

癸卯一行只试二月奎起、保留娄的直走、重奎氐和六重，未测试实测月亮所在宿。现代窗口不命中不等于历史上不可能；旧历算法、年代与节气时刻另须证据。本题只作反例筛查，不倒推古书日期。
