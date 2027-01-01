# SESSION-3074　天将六合能否落到辛亥的干支上

2027-01-01 · D8 · [前篇](SESSION-3073-D8-BIFA-82-VOID-SEAT-AND-BROKEN-CHAIN-R1.md) · [程序](research/harmony-general-3074-r1.py) · [九例与六表](data/harmony-general-3074-r1.json) · [测试](../tests/test_liuhe_3074.py)

**不能。** 辛寄戌、支亥，两处都在天将六合不能落到的地盘区间。即使允许任意一支起贵，仍然如此。辛亥五局的午未却正是地支六合。这给[2673](SESSION-2673-D8-BIFA-THREE-SIX-HARMONY-AND-HIDDEN-CONFLICT-R1.md)留下的五附例提供了区分解释的办法。

## 先定“居”的位置

[四库系卷十 40b–42a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L720-L747)先按三合四局列出未、戌、丑、辰，继举乙酉、三丙及末五例，五例后换叶再谈天将六合。[《集成》480 册页 66](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/66)下栏同见五例与后句。换叶本身不能决定分句。

[同书卷一 47b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L773-L779)与[卷一录文](https://zh.wikisource.org/wiki/六壬大全_(四庫全書本)/卷01)有“六合不临申酉戌亥子丑”。从贵、蛇、朱、六顺序独立推导，若贵落亥子丑寅卯辰，顺三宫到寅卯辰巳午未；若贵落巳午未申酉戌，逆三宫到寅卯辰巳午未。故六宫各有两个起点，其余为零。程序对 12 起贵支 × 12 位移逐项与独立 JS 对照。这里限定地盘，不能推出天盘申酉等永不乘六合。同一条下文还为十二支列名，须另查“临”“乘”、通表与实用域，不替原文消掉张力。

## 逐图复核五例

表中“合哪传”只查干上或支上与传中某支的地支六合。最后一栏逆推全部十二种天盘贵人起支中能让六合居干或支本位者。逐局图已点开，细字以同页录文互核。

| 日局与《集成》图 | 两上 | 六表同传 | 地支合哪传 | 可用贵人起支 |
|---|---|---|---|---|
| [辛未九，481 页67](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/67) | 寅亥 | 亥卯未 | 干合初亥 | 寅、申 |
| [壬午九，481 页98](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/98) | 卯戌 | 未亥卯 | 支合末卯 | 丑、未 |
| [辛亥五，482 页50](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/50) | 午未 | 未卯亥 | 干合初未 | 无 |
| [壬寅五，482 页25](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/25) | 未戌 | 戌午寅 | 干合中午 | 丑、未 |
| [戊申五，482 页41](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/41) | 丑辰 | 子申辰 | 干合初子 | 辰、戌 |

前两图解皆言面前六合。辛亥图干午支未，昼贵午，六合在天盘卯，恰在中传；夜贵寅，六合在亥，恰在末传。两者均不居干支上。壬寅解文明称三六相呼，戊申更把干上丑合子说出。按[2155](SESSION-2155-XINGLI-XIEJI-NOBLE-THREE-PROFILES-AND-DAYLIGHT-BOUNDARY-R1.md)三种起贵表各试昼夜，末五例中只有辛未能使支上乘六合，A、B 在夜，C 在昼。壬午、壬寅所需的丑未并非壬的两贵，戊申所需辰戌不在三表中。更换三传也无法改变干支处乘将。

## 四种解释不应并成一个条件

首例乙酉九局两上申丑，传申子辰，丑合子。按 A 昼勾贵常、夜贵勾常，都是三个土将。三丙五局干上丑，丙申、丙辰传子申辰，丙子传申辰子。三者丑合水局之子，却没有一例子居中传。故开头“中间一字”以三合中的四仲解释更通。

| 判据 | 九例中命中 | 六表逐表命中 |
|---|---:|---|
| 干上或支上合三合局四仲 | 7 | 均为同十键 |
| 合实际中传 | 2 | K/T/D/F/S/Y 为 8、8、10、10、9、9，与上一行各仅重三键 |
| 合任一传 | 9 | 各 29 键 |
| 天将六合居干或支上 | 按 A，丙辰夜、辛未夜 | A 昼夜分计 42、44、44、52、52、52 次 |

据此可将末句视作另附较轻一法，五例仍接地支相合层，至少比把五例全部绑定天将六合少四个反例。九例全中的是事后宽读，不能因此将其余二十键都列为古注明式。特别保留辛未、辛亥只合三合局非四仲支的例外。日局与天将配置分账。

执行 `python study/research/harmony-general-3074-r1.py`。六表沿用[3064](SESSION-3064-D8-SIX-TABLES-AND-THREE-PUNISHMENT-ORDER-R1.md)的缺读边界。书内解释与模型覆盖分列，未新增正式见证。
