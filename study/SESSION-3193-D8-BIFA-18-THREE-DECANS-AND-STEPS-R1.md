# SESSION-3193　三传分属三旬空，为什么等步时只能退二

2027-01-01 · D8 · [前篇](SESSION-3192-D8-BIFA-19-TAI-AND-SEAT-STAGES-R1.md) · [程序](research/three-void-steps-3193-r1.py) · [逐局记录](data/three-void-steps-3193-r1.json) · [单测](../tests/test_three_decans_3193.py)

**若初中末依次在本旬、后旬、再后旬的空支里，并且三传等步，步长只能退二。** 但退二只约束步长，仍须核对哪一支发用。原列乙卯恰好能把两种取初分开。

[四库卷九](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L474-L479)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)、[集成页 46](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/46)。旧[2141](SESSION-2141-FUTURE-XUN-FIVE-KEYS-AND-LIANRU-SCOPE-R1.md)据原列五个起点复算，以下不先填起点，逐表扫描，再与[《直指》](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)逐局核。此处是旬序窗口，没有给传位指定现实天数。

### 从六个位置反推步长

一旬十日，下一旬首在十二支圈上退二。若本旬空支为 a、a+1，则第 i 传所在窗口的两支是 a−2i 与 a−2i+1，i 从零算。命中支写成 a−2i+eᵢ，余项只能是 0、1。等步要求 e₀−2e₁+e₂ 是十二的倍数，其范围只在 −2 至 2，故为零。三项必须全同。反过来，初支本空且每步退二必全中。

程序对每一可读传逐位检测，未把等步当前置条件。六表所有命中都在第三局，均为普通上取。末支在本旬既不本空也不坐空，三传本旬空码恒为 120。

### 与五个明例逐一对齐

| 第三局 | 传序与分歧 |
|---|---|
| 甲子 | 六表戌申午 |
| 甲申 | D/F/S/Y 午辰寅，K/T 午寅辰，起点相同，中末倒序 |
| 乙卯 | F 丑亥酉，其余五表亥酉未 |
| 丙辰、丁巳 | 六表丑亥酉 |

[《直指》乙卯三 L11123、11133](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)财、长生、辛酉末实，另说丑加卯临支发用。乙卯四课寅乙、子寅、丑卯、亥丑，丑亥两下贼俱阴。原列“丑加卯”与 F 同，不应自动换成多数表的亥。甲申三 L4686 说午在宅上、本空及寅遁庚，未由这句单独断中末。

### 原列以外的命中

六表共同九局，除甲子、丙辰、丁巳三例，另有乙丑、乙酉、乙亥、戊午、己酉、庚寅。戊午三 L11820 明说初中空陷，末酉仍在。与跨旬末酉可空不冲突。

K/T 各十局，D、F 各十一，S/Y 各十二。D 有丁卯而 F 无，F 有乙卯而 D 无。甲辰三 S/Y 寅子戌命中，其余戌申午不合本日三旬，L8995、8999 的初财中申末午又支持后者。不能按能否命中某格筛选底本。
