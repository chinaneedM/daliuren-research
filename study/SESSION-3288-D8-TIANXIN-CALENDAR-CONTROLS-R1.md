# SESSION-3288　三例落回现代日历，丑月为何能见两个月将

2027-01-01 · D8 · [前篇](SESSION-3287-D8-TIANXIN-MONTH-CONSTRAINT-R1.md) · [程序](research/four-build-calendar-3288-r1.py) · [逐局记录](data/four-build-calendar-3288-r1.json) · [单测](../tests/test_tianxin_3285.py)


**三例的年月日时与盘移都能在同一套节月、中气换将模型里构造出来。** 这排除了“丑月只能用一个固定将，所以两个例子必有一误”的推理。没有据此给古例断代，也不证明原作者使用了现代节气表。

### 输入和复算

香港天文台公农历对照表 [1990](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/1990.pdf)、[2031](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2031.pdf)、[2044](https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/2044.pdf)。查香港民用日期，所取三天均不在节或中气当日。时直接给地支，不从钟表倒算。以立春分年，节分建，按[3287](SESSION-3287-D8-TIANXIN-MONTH-CONSTRAINT-R1.md)中气前 B、后 A。日序以 [2000-01-07 甲子](https://www.chinesecalendaronline.com/zh/2000/1/7.htm) 起算，另用公历儒略日数整数加 49 对六十取余核对，两者检算日期换算，共用干支纪元约定。月干、时干按五虎、五鼠起算。

| 公历 | 农历标签 | 节与中气 | 四柱 | 取将与盘 |
|---|---|---|---|---|
| [1990-01-08](https://calendar.8s8s.net/ganzhichaxun.php?d=8&m=1&y=1990) | 十二月十二 | 小寒5日、大寒20日 | 己巳 丁丑 癸酉 丁巳 | 丑将癸酉五 |
| [2031-01-24](https://calendar.8s8s.net/calendar/2031/2031.1.24.html) | 正月初二 | 小寒5日、大寒20日 | 庚戌 己丑 甲子 乙丑 | 子将甲子二 |
| [2044-08-24](https://www.chinesecalendaronline.com/zh/2044/8/24.htm) | 闰七月初二 | 立秋7日、处暑22日 | 甲子 壬申 乙巳 乙酉 | 巳将乙巳五 |

公历行链接供核日干支。农历标签与节气取天文台，表中年、月一律按上列节法自算。2031 年正月初二尚未立春，农历年已换而按立春仍庚戌。它只能复现按建取丑的读法，不能举作农历十二月的实证。2044 年同理只能核申月，不能省略闰字。三例中 1990 年一例的月名和节建都容易核对。

### 逐例强换另一将

- 癸酉巳时改子将，落六局，四上申卯辰亥。K/T/D/F 卯戌巳，S/Y 亥午丑，两组都不能含巳丑酉。用丑将才六表同得巳丑酉，四建亦依传序。
- 甲子丑时改丑将为伏吟，四上寅寅子子，传寅巳申，失去原例四上与回还。原子将四上丑子亥戌，子亥戌尽在上。
- 乙巳酉时改午将为四局，四上丑戌寅亥，传丑戌未，连课内也不齐。原巳将只支持[3285](SESSION-3285-D8-TIANXIN-LESSONS-AND-UPPERS-R1.md)的课内读法，不能解决[3284](SESSION-3284-D8-FOUR-BUILDS-CONTRADICTION-R1.md)所证的四上矛盾。

日历控制只说明可实现性。要分辨书中取将依据，还需要同一原刊明确可定年的占例、地时与交节依据，或直述换将法的文字。未改排盘程序。
