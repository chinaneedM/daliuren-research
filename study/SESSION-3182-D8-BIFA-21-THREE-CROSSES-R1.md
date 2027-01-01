# SESSION-3182　交车三交为何子午无，四例之外辛卯如何算

2027-01-01 · D8 · [前篇](SESSION-3181-D8-BIFA-21-LODGES-AND-RELATIONS-R1.md) · [程序](research/four-centres-3182-r1.py) · [逐局记录](data/four-centres-3182-r1.json) · [单测](../tests/test_cross_3180.py)

**“子午日无”有位置上的理由。** 但交车而传皆四仲，在所查六表有七个可读例，原列四例不能穷尽。辛卯尤其不能仅因伏吟就剔除，《直指》明列三交。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L607-L609)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 48](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/48)、[卷六三交课](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_006.txt#L1005-L1053)。四库录“子午巳無”，集成录“子午日無”。取后一读检验。卷六的四仲加支辰阴阳、三传皆仲、将逢阴合，与后段后雀阴合分别核，未合并成单一规则。

### 不用三传的证明

子为零，仲支除三余零，季余一，孟余二。干寄 H、支 B，交车限定干上 X=1−B、支上 Y=1−H。四仲日共二十日，均非同宫。X 必为季，故若要求四课上神全部仲，连原例也无解。

子午日配阳干，寄寅巳巳申亥皆孟，故 Y 也必孟，十日全不合仲临支。卯酉配阴干，寄辰未未戌丑皆季，故 Y 必仲，又因位移是三的倍数，支阴也必仲。无需假设昼夜。这个证明以“仲加支”为条件，不涉及仅凭日时皆仲的异说。

### 十日再看传

| 日局 | 三传 | 昼将、夜将 |
|---|---|---|
| 丁卯十 | 酉子卯 | 朱后常、贵玄空 |
| 己卯十 | 酉子卯 | 六贵玄、后常青 |
| 丁酉四 | 午卯子 | 白勾蛇、玄空六 |
| 己酉四 | 午卯子 | 空六贵、阴白勾 |
| 辛卯一 | 卯子午 | 六空贵、蛇阴勾 |
| 乙卯七、辛酉七 | 卯酉卯 | 昼皆玄六玄，夜白蛇白、后青后 |

六表同见上七。乙酉一辰酉卯、癸卯四戌未辰排除。癸酉十局五表辰未戌、T 缺。[2676](SESSION-2676-D8-GUIYOU-ENDPOINT-COLLATION-AND-SANJIAO-MASKS-R1.md)取传代理还留午卯子候选，若用它将另添一局。不能拿列表吻合倒选取传规则。

### 四例到底多了什么

六表中三支互异留五，再要求按盘移连续两步留前四。仅要求连续两步却会保留返吟。此为区分原列例的办法，并无明文要求一律如此。[《直指》L989、3613、3631、7511、7515、10090、10101](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)前三日见三交，己酉四虽同丁酉四传序，却题高盖，末引课经作“交车三合”，下接二三事。午卯子不能当成完整五行三合。

[《直指》辛卯一 L6147、6151](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)题三交，正文卯子午，又记毕法卯子卯。[1115](SESSION-1115-FUYIN-ZIMAO-CYCLE-CROSSBOOK-R1.md)、[1732](SESSION-1732-XINMAO-FUYIN-MAOXING-SPECIAL-CHAIN-R1.md)已分两读。[2675](SESSION-2675-D8-BIFA-CROSS-HARMONY-TEN-TYPES-AND-HOST-GUEST-TRANSMISSION-R1.md)的重复支来自其代理口径，不能套给六表。改末字后空码由 003 变 000，仍传皆仲。

四个列例八时段，传中任见太阴或六合仅四。放宽到后雀阴合为六，雀玄阴合也为六。但后者增加丁卯夜、失去己卯夜，时段不同。卷六午将卯时丁卯十是昼朱后常，正能排除每例必见阴或合。记录中时将组合为可能值，除明例外均未填入实占。
