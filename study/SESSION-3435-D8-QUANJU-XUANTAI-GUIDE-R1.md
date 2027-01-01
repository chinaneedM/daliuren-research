# SESSION-3435　全局、稼穑与玄胎的读盘导引及七百二十局复核

2027-01-01 · D8 · [前篇](SESSION-3434-D8-MENG-GENERALS-R1.md) · [程序](research/quanju-xuantai-guide-3435-r1.py) · [逐局记录](data/quanju-xuantai-guide-3435-r1.json) · [单测](../tests/test_lianzhu_3435.py)


接 [3221](SESSION-3221-D8-BIFA-01-100-RESEARCH-GUIDE-R1.md)、[3238](SESSION-3238-D8-KEJING-CUIYAN-POSITION-GUIDE-R1.md)、[3255](SESSION-3255-D8-WULEI-AND-REFERENTS-GUIDE-R1.md)、[3272](SESSION-3272-D8-RESCUE-HARM-AND-CHART-GUIDE-R1.md)、[3301](SESSION-3301-D8-KEJING-ORDER-AND-POSITION-GUIDE-R1.md)、[3318](SESSION-3318-D8-SANJIAO-AND-CANOPY-GUIDE-R1.md)、[3342](SESSION-3342-D8-TIANYU-AND-ERFAN-GUIDE-R1.md)、[3382](SESSION-3382-D8-SANYIN-JIELI-GUIDE-R1.md)、[3418](SESSION-3418-D8-LONGZHAN-LIDE-GUIDE-R1.md)。本篇只导读卷八全局到玄胎。若先学一例，取甲寅十，循 [481册5面](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/5) 图读四课，再将丙申十换进同一张天地盘。比较发用理由，最后才看课名。

### 先问古书正在点名什么

|读到的对象|先核|可判别的例子|
|---|---|---|
|全局|列举的是三支还是传序，是否另起方例|丁亥十昴星亦炎上，丙子十二只合曲直附例。[3419](SESSION-3419-D8-QUANJU-TITLES-R1.md)、[3422](SESSION-3422-D8-QUZHI-STEMS-R1.md)|
|三合论将|一传所乘、三将成组、传与上神的关系|丙子五夜末子兼两合，另有中辰与丑破。[3420](SESSION-3420-D8-RUNXIA-GENERALS-R1.md)|
|炎上|本盘、另起盘|辛酉九本盘亥上卯，罡加日建后亥上午。[3421](SESSION-3421-D8-YANSHANG-SEATS-R1.md)|
|曲直|卯临何座、在哪一传|辛未五、己卯五、丁巳五卯各占初中末，皆卯加未。[3423](SESSION-3423-D8-QUZHI-MOUNTS-R1.md)、[3424](SESSION-3424-D8-TRINE-ROTATIONS-R1.md)|
|从革|单支、三土将、整局生克|丙戌五土生金又泄火，癸酉五、九土生金继而生水。[3425](SESSION-3425-D8-CONGGE-INITIAL-R1.md)、[3426](SESSION-3426-D8-GUI-METAL-R1.md)|
|稼穑|四季支、初辰、勾陈位置|乙丑一辰乘勾，癸未十夜勾在中。另查丁马。[3294](SESSION-3294-D8-EARTH-ZHIZHI-THIRTY-NINE-R1.md)、[3296](SESSION-3296-D8-EARTH-THUNDER-AND-FOUR-GENERALS-R1.md)、[3427](SESSION-3427-D8-JIASE-CHEN-R1.md)|
|玄胎|孟、受气、胎、月生气|甲寅与丙申两例，土的两种胎位，天后初财八局再分空实。[3428](SESSION-3428-D8-XUANTAI-TWO-FIGURES-R1.md)、[3429](SESSION-3429-D8-RECEIVED-QI-R1.md)、[3430](SESSION-3430-D8-XUANTAI-WEALTH-R1.md)|
|课名与并列词|课体、解断、位置及可同时出现的将|丙寅十题外元胎。玄雀勾不能都作课传上的将。[3431](SESSION-3431-D8-XUANTAI-TITLES-R1.md)、[3432](SESSION-3432-D8-MENG-PAIRS-R1.md)、[3433](SESSION-3433-D8-FOUR-HORSES-R1.md)、[3434](SESSION-3434-D8-MENG-GENERALS-R1.md)|

### 独立实现复核

直接读取 2846、2847 两份转录汇成 S，按地支整行错位建上下两表，再由贵人所坐决定顺逆，自行按将号计算所乘。三传支组以集合判断，马位改用日支逐项表，六合用两支编号之和。程序不导入本组程序或生产排盘，未重新抄录底表，所以这是实现复核，不是新增版本证据。

* 720 键中三合 118，水火木金各 28、18、41、31。方例另 41。甲戊丙庚中亥卯未为零，寅卯辰三例。支合与天将六合在同一局同一时段 16 次，同位 6 次。
* 纯土 39，辰初 7，昼夜初将落指定四将 4 次。俱孟 124，传见日马 103，课传集齐四孟 42。初财 31，复核到同一组八个天后键。玄雀勾同见零次。
* 不将同一组计算重复累加。传序与地座回看 [3274](SESSION-3274-D8-XUANTAI-DIRECTION-AND-STAGE-R1.md)、[3275](SESSION-3275-D8-XUANTAI-SIX-TABLE-BOUNDARY-R1.md)、[3277](SESSION-3277-D8-MENG-RECONCILIATION-R1.md)、[3289](SESSION-3289-D8-TRINE-SEVENTEEN-AND-OUTLIERS-R1.md)、[3290](SESSION-3290-D8-TRINE-TWO-SHIFTS-PROOF-R1.md)，胎财六干子集回看 [3185](SESSION-3185-D8-BIFA-19-20-MONTH-AND-FIRST-R1.md)、[3278](SESSION-3278-D8-TAI-MONTH-AND-FIRST-USE-R1.md)。每个例子均只支持所核范围，未作效验推论或变更软件。

下一段从连珠入手。先固定相邻关系，再核“朝日”“朝支”的起止，尤其不要因“支上”二字就忽略支阴与日支本位。
