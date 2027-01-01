# SESSION-3119　太阳射宅为什么能反推出占时

2027-01-01 · D8 · [前篇](SESSION-3118-D8-BIFA-59-CANOPY-AND-FIRST-TOMB-R1.md) · [程序](research/sun-house-3119-r1.py) · [逐局记录](data/sun-house-3119-r1.json) · [单测](../tests/test_sun_tiger_3119.py)

**月将加时起盘，若这颗月将正落地盘日支，则占时就是日支。** 不能既保留乙卯日子将临卯，又任意从卯时换成夜占。宅上同见子，只证明盘的位移，仍须知道月将才有太阳这一层。

[四库卷十](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L161-L171)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)、[集成页 59](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/59)与[卷九第三十九法](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L1152-L1175)对读。取十二支序号，月将 m、时 h、日支 b，天盘位移 d=m−h，宅上 y=b+d。于是 y=m 当且仅当 h=b，均按模十二计算。这是位置恒等式，不需先选换将历法。

### 两例与两个反向检验

- 丙午九局，支午上戌，进四。戌为午墓。若戌将，必午时。若改用子将申时，仍进四，太阳已移申上。[《直指》丙午九 L9591、9601](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)解曰先说墓覆宅，课经另设戌为月将，其后占验恰列子将加申。三层叙述不可合成同一组月时。
- 乙卯四局，退三，干丑支子。子将卯时，A 昼贵子，子水生卯木，甲寅旬空子丑。与[《直指》乙卯四 L11138、11148](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)区分两上神空与另附太阳条件相合。同局改酉将子时，宅上仍子，已非月将，且夜贵为申。
- 把六十日、十二月将、十二时全配，共 8640 组形式输入。射宅 720，按[3106](SESSION-3106-D8-BIFA-46-JOINT-INVERSE-AND-BOUNDARY-R1.md)固定卯至申为昼余 360，太阳同时乘贵 30，再限生宅 9，再限太阳旬空 3。除乙卯四外有丁卯五亥将、庚申八丑将。太岁、占者、节令均未由日局推定。

### “夜方”有两个层次

固定贵人座在亥至辰顺、巳至戌逆，玄武距贵人顺数九步，顺则地座从亥退三至辰退三，逆则从巳进三至戌进三，均只到申酉戌亥子丑。分昼夜各 720 局，每座各 120。故若玄武正乘月将，按卯酉分昼夜，昼只剩申。卷九壬申返吟取寅将申时，昼玄乘寅临申。辛亥十二取亥将戌时，夜玄乘亥临戌。二例能区别天盘所乘与地盘所临。

然而卷九紧接着明说逐季论出入，另谈酉戌。固定分段可复原一层排将法，不能据此说酉、戌必见或必不见太阳。核实际可见性须另给地点、日历、时刻和地平条件。此处“太阳”沿用月将名义，未拿星历去替古书判吉凶。
