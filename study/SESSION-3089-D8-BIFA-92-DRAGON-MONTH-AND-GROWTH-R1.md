# SESSION-3089　龙加生气，“生干之神”能否只取一种生

2027-01-01 · D8 · [前篇](SESSION-3088-D8-BIFA-91-HORSE-TIGER-AND-VOID-R1.md) · [程序](research/dragon-growth-3089-r1.py) · [全部干上青龙](data/dragon-growth-3089-r1.json) · [单测](../tests/test_tiger_3087.py)

**四组月份和四个旬空例都能还原，但一套单义的“生”不能同时解释四组。** 丙丁例两义同中，戊申只合土长生在申，己巳只合火生土；戊午则是应保留的反例。第九十二法题为龙加生气，前一批导航的“龙财”简写有误。

[卷十 53a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L944-L951)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)与[集成页 69](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/69)。据[卷一月神](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L154-L161)及[逐月表](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L188-L349)，正月子顺十二，月数取文本序号，不擅折公历日。沿[3069](SESSION-3069-D8-BIFA-77-GENERATION-AND-STAGE-REFERENTS-R1.md)，分开支五行生日干、日干本行长生、逐月生气。

| A 表干上乘龙 | 月生气 | 五行生干 | 本行长生，土从申 | 旬空日 |
|---|---|---|---|---|
| 丙四局寅夜 | 三月寅 | 是 | 是 | 丙午 |
| 丁六局寅夜 | 三月寅 | 是 | 是 | 丁未 |
| 戊十局申昼 | 九月申 | 否，土生金 | 是 | 戊寅 |
| 己三局巳昼 | 六月巳 | 是 | 否 | 己亥 |
| 戊十二局午昼，另测 | 七月午 | 是 | 否 | 戊子 |

每套 1440 组，先筛干上青龙各得 132 组，每组只配一个月。原列四行各有六日，A、C 还原 24 组，所列空日各一。B 仅合 12 组，丁移昼、己移夜。月生气的月份不因换贵法改变。原文“余干无例”是干的范围，不能读成已明文否定同干另局。

## 能排除什么解释

- 只取五行生干，A 得 24 组，拿戊午六组替换了原列戊申六组。总数与原列相同，日局不符。
- 只取长生，土从申时得 18 组，漏己。改土从寅，戊换四局寅夜，仍漏己。戊午在表内指戊干上午，并非特指戊午日。
- 两者取并集，土从申时得 30 组，包含全部明列。再要求龙所乘在四孟可回到 24 组，这个限制是见例后拟合的，月生气诀本身遍及十二支，尚无明文允许增设。

[481 册页 86 下栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/86)、[页 87 上栏](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/87)戊寅十局解兼述申脱气、长生、旬空及发用昼青，提供同一支能“脱”又能“生”的参照。戊寅十二局同在页 87，干上午，解另论火生身；此条不能补成七月明例。一个可供异本判别的问题，是是否明确收戊日午加巳昼龙且七月，或另要求孟支。证据不足时分别保留支、将、日干关系、长生口径、月序及空态。

运行 `python study/research/dragon-growth-3089-r1.py` 及 `python -m unittest discover -s tests -p 'test_tiger_3087.py'`。下一步用六表查第九十三法已知十六例的实际取舍。
