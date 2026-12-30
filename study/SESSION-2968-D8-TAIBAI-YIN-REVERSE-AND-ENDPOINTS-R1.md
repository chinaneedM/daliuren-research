# SESSION-2968　同一河图数为何给出两个起将日

2026-12-30 · D8　[前篇见证](SESSION-2967-D8-MONTHLY-GENERALS-TEXTS-AND-NINTH-MONTH-R1.md) · [复算](research/monthly-general-count-2969-r1.py)

[哈佛燕京 T 8914 4272 第十册](https://commons.wikimedia.org/wiki/File:Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf)目录列清钞本、1860至1911。卷三十四图[65](https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf/page65-1920px-Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf.jpg)、[66](https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf/page66-1280px-Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf.jpg)、[67](https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf/page67-1920px-Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf.jpg)、[68](https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf/page68-1280px-Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf.jpg)、[69](https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf/page69-1280px-Harvard_drs_49412623_太白兵備統宗寳鑑_v.10.pdf.jpg)，一正至四背。图65“錯看日纏為月將”，图66分交节、见合支、连根数起，阳顺阴逆。图67至69列十二月。只以该抄本为证，不上推成书年代。参[HY5849](https://www.shidianguji.com/zh/book/HY5849/chapter/1l1bunmf8e0w0) L11–34、[SDZJ0646](https://www.shidianguji.com/zh/book/SDZJ0646/chapter/1kg32qz17vzfe) L7–22。

## 逐条对照

把子至亥依次编为0至11。起日支为 b，连根数 n，顺得 b＋n−1，逆得 b−n＋1，取十二的余数。依各书先记录明列终支，再测试公式。表内末列为《宝鉴》时字。

|月序|见支|数|眎斯日|宝鉴向|宝鉴日|宝鉴时|
|---|---|---:|---|---|---|---|
|正|亥|6|辰|逆|午|亥|
|二|戌|4|丑|顺|丑|戌|
|三|酉|9|巳|逆|丑|酉|
|四|申|4|亥|顺|亥|甲疑|
|五|未|7|丑|逆|丑|未|
|六|午|2|未|顺|未|午|
|七|巳|7|亥|逆|亥|巳|
|八|辰|3|午|顺|午|辰|
|九|卯|8|戌|逆|申|卯|
|十|寅|3|辰|顺|辰|寅|
|十一|丑|6|午|逆|申|丑|
|十二|子|1|子|本日|子|子|

两法各自含首均复现12行。若第一步就离开起支，各自0行。两表相差四行，集中在正、三、九、十一。**只见五、七月同支，不能证明同向。** 顺逆同终点恰要求2(n−1)被12整除，阴将数七时前后各六支相遇。六个阳将则方向本来就同。

## 原字和计算的限度

- 图67左三正。三月丑日下作酉时，四月亥日下字中竖只下出，形近甲，与该行和右邻的申有别。两录文四月也见甲。保留甲疑，不回填申时。图68左四正八月末午日辰时，“自辰日”下字暂不定。
- **逆数的终支不能直接当日期。** 例如正月亥日逆数六得午。往前五天和往后七天都到午，二者相隔十二日。文中有迟留、交节后等限制，可用于排查，仍需带实年月的换将例定位。故本次只验证支序，不将逆向直接解释为退回过去日期。
- 《眎斯》九月戌日卯时、《尋原》两图戌日戌时、《宝鉴》申日卯时，是日支与时支两处分别变化。存为两列，不能仅以“卯将”合并。

## 复查与续接

对照[2969](SESSION-2969-D8-YIWEI-FIRST-HAI-AND-RAIN-WATER-R1.md)的正月推日时只用顺数原例。《宝鉴》另待明确反向跨日算例与异本甲时。没有变动取将候选、课盘或断课规则。
