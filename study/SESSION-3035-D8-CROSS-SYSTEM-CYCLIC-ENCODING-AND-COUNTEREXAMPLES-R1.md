# SESSION-3035 D8｜跨术数循环编码：同形安命、取卦同余与宫名反例

2026-12-31。固定六壬基线 487959a996b825bd6829b968e10a745ff3115eb5，tree 3c8ee882c488e82a015733cee2e414b84b9655f3，[CI 52925835667](https://github.com/chinaneedM/daliuren-research/actions/runs/52925835667)五项成功，839 tests；R3固定头树297绑定、3375工作路径、923来源、8120见证、249增量、189 OPEN/P0=1；旧NEXT 846行、136695码点、312425字节、SHA256 c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4。承3019、3020、3034。此次跨仓均实际读取固定提交下的公开研究档案，核对文字层和独立有限域运算；不冒称重开各仓既有原影或完成各仓权威启动、全部CI及全台账去重。天问固定取证头部分CI在运行，面相后续HEAD变化，故保留证据快照，不混入后来版本。

## 一、名义十二月、十二时的同形与反控制

[六壬指南卷一](https://zh.wikisource.org/zh-hans/六壬指南/1) 本次实读L124–130（turn221353view0）：十二月将、月将加时及顺布天地盘；[五行大义卷二论合](https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_02_g.html)（turn221353search1）保留斗建与日月会次的解释。已有3020相位反例：名义月建与月将六合不等于节、中气之间实际总是六合。原古籍影页未重开。

天问[15AU](https://github.com/chinaneedM/ziwei-bazi-model/blob/41d1f1e3a59af11d70262716b0231635564cbacf/docs/research/TIANWEN-15AU-YUANHAI1600-XUDAOZANG1607-CROSS-SYSTEM-ANMING-MECHANICAL-BRIDGE-R1.md) 旧核1600喬山堂渊海子平大全（06593卷一p3，卷六p160刊记）、1607续道藏卷一（NLC892 411999007380第167册p29–32）、南阳堂七卷本卷三（NAJ子060-0001图73–75）三类安命；本次直接回读§1–3、§6.1–2及其原页定位，不计新原影。另实检[识典南阳堂卷三](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzooy7dkbhh)（turn162984search3）和[紫微全书卷二录文](https://zh.wikisource.org/zh/紫微斗數全書/卷二)（turn162984search0）安身命例、安十二宫例。另[朝鲜紫微数辰命](https://github.com/chinaneedM/ziwei-bazi-model/blob/41d1f1e3a59af11d70262716b0231635564cbacf/docs/research/TIANWEN-R1-ZIWEISHU-CHEN-LIFE-PALACE-20261227.md)的巳起正月、月逆时顺及同扇地支/月注不同栏证据，提示不可用某一安命法覆盖所有古图。该档案为前人工作见证，未重新核图，不直接并入本次四种输入表。

子0至亥11，普通月m=1..12，时h=0..11；名义月建b=m+1，月将j=-m，均模12。六壬H(x)=x+j-h；1600/1607 L=4-m-h；南阳堂N=m+1-h、身B=m+1+h。故H(辰)=L；若用建替换将，则H式在x=0输出N，**这只是比较用的代换，不是六壬起盘法或真实紫微月建输入**。名义月份、农历出生月和实际节月/中气的定义不同，不以同号认同一时刻；1607身宫按日数分支，不能沿用南阳堂身法。原15AU已证两古安命同函数144/144；本次增量是六壬名义月将映射的固定位置比较。

穷举144组及12候选固定地盘位：L与H(x)吻合数[0,0,0,0,144,0,0,0,0,0,0,0]；N与H(x)为[0,24,0,24,0,24,0,24,0,24,0,24]；L与N 0/144。可直接证明L-H(x)=4-x，N-H(x)=2m+1-x。辰是看过目标函数后求得的相位，不能当事先预测的独立证据：任一相同系数的仿射公式都能由相应固定位置产生。需更早、可断代的原文或实际算法联系才可讨论传承。固定南阳堂普通月时，命身差2h；144输入→72个有序对，恰为同奇偶的宫对，每对2原像（m、h同时加6，月序循环），24输入命身同宫，24对宫；不代表命盘全同，15AU已有命身相对位控制，本次只新报成像数和二对一反解限制。几何同形不决定共同历史、真实历日、出生瞬间或预测效果。

天问[Batch09A](https://github.com/chinaneedM/ziwei-bazi-model/blob/41d1f1e3a59af11d70262716b0231635564cbacf/docs/FUSION-CHART-HISTORICAL-PROVENANCE-AUDIT-BATCH-09-TIME-SOLAR-TERMS-BAZI-YEAR-MONTH-A.md)明确八字节起月建、立春年界与现代交气实现分层；不据六壬月将或紫微农历月推改八字。旧3020有丑未同支、辰戌相冲的相位反例，须作为跨术数实际日期对齐时的控制。

## 二、梅花：共享整数同余，但编码不同

梅花[B844](https://github.com/chinaneedM/meihua-yishu-research/blob/240aca7176795b65730dea9bcbae31adbe4a3e6e/docs/batches/B844-CASTING-FULL-MONTH-DAY-ALIAS.md)、[B1040](https://github.com/chinaneedM/meihua-yishu-research/blob/240aca7176795b65730dea9bcbae31adbe4a3e6e/docs/batches/B1040-METHOD-LEVEL-TIME-ANCHOR-CROSSWALK.md)原来已区分年月日时取数、事件观察、应期及月日替代；[梅花卷一](https://zh.wikisource.org/zh-hans/梅花易数/卷一)（turn430230search0）年月日时起例、[季本梅花数](https://www.shidianguji.com/zh/book/7398438943139561524/chapter/1kbmc0gwj26fv)（turn430230view0 L17–31）本次实检文字；不得推广到全部起卦法、断卦或应期规则。

设y,m,h分别取1..12，d=1..30，A=y+m+d，T=A+h。F=(A mod8,T mod8,T mod6)，0余数分别对应传统8、6。全矩形名义输入12×12×30×12=51840，并非实历或等概率样本；实际JS枚举得到192种本卦+动爻状态。全部384个独立直积候选中，下卦数与动爻数同奇偶的192种恰可达到，其余192不可能；同余必然性来自共同T，而非宇宙机制。每个状态原像153–384个（仅此形式域，不能当占验频率）；之前B844固定年时月日和差24的同盘条件已成立，不重复报为新发现。

对A的24余类、12时数共288组，固定A只推进时支标签：h<12时下卦余数+1 mod8，h=12回子时标签1时变为+5 mod8；动爻余数始终+1 mod6。真实跨日时年月日数可能同时改变，本次不把固定A的标签回绕冒充实际跨夜。与六壬/南阳堂固定月、逐时-1 mod12不同，不能将梅花的时数映射当Z12到Z8的加法同态（12不整除为8的周期）。对于同一个整数t，(t mod12,t mod8,t mod6)以24为共同重复周期；只是有限同余精确表示，不证明所有术数共享24时空实体。不同术数的输入类型和锚点必须保留。

与[梅花B1039八阶幻圆](https://github.com/chinaneedM/meihua-yishu-research/blob/240aca7176795b65730dea9bcbae31adbe4a3e6e/docs/batches/B1039-EIGHTH-ORDER-MAGIC-CIRCLE-AND-NINE-PALACE-AUDIT.md)及[六壬3034](SESSION-3034-D8-ODD-MAGIC-SQUARE-TORUS-AND-LIUREN-CONTROL-R1.md)并行：0..63的八数和252、1..64的八数和260可经统一+1精确转换；3/5/7/9阶方阵公式适用于奇阶，不直接生成8阶幻圆。只共享相似不变量、构图与反例方法，不将洛书、六十四卦、环面混成一图。B1039原已检验720种爻位置换中24种保全部线和、非封闭群；3034已检验跨边界对角线不普遍等和，不因图形美观推古史或预测。

## 三、面相十二宫：共享分类候选而非共享圆周坐标

面相[札记048](https://github.com/chinaneedM/mianxiang-research/blob/c3d6f46c906c0239698b600e7948457ff679cf58/research/RESEARCH-NOTE-048-1587-CHARTS-AGE-AND-PALACES.md)§5此前直接核明1587本卷一20–24页、1602本32–35页，及1925铁关刀卷三81–88页；本次复用前案页级表，不称重开原图。[NA09052卷一](https://www.shidianguji.com/book/NA09052/chapter/1m584r0vokfm1)（turn221353search3）为另一本数字录文，按札记047订正为1778系统，不能充作1587原页。面相[札记092](https://github.com/chinaneedM/mianxiang-research/blob/c3d6f46c906c0239698b600e7948457ff679cf58/research/RESEARCH-NOTE-092-GONGDU-24-27-12-REGION-SCHEME-CROSSWALK.md)还区分公笃命宫在印堂、山根或二者间的任务语境，不套用一个全局坐标字典。斗数十二宫次序与安身命取自上列卷二及南阳堂卷三。

面相篇序：命、财帛、兄弟、田宅、男女、奴仆、妻妾、疾厄、迁移、官禄、福德、相貌。紫微篇序：命、兄弟、妻妾、子女、财帛、疾厄、迁移、奴仆、官禄、田宅、福德、父母。仅为主题索引将男女/子女、奴仆/仆役、妻妾/配偶规范为候选类别，不断言词义、对象或脸部范围完全同一；相貌与父母保持独立。两表11主题候选重叠，原序仅命、福德2同位；将两个篇序形式性看成12索引，试遍12平移×2方向，最大4/12（反向命起：命、田宅、奴仆、疾厄）。这一反例排除单靠全局旋转/反射得到全部宫名序列的假说；面相本来就是部位与篇目而非等距循环，不能因此断其有实际圆周几何或预测效力。不把名称用于判断个人性格、贫富、职业或医学问题。

## 四、候选共同底层与证据门禁

共同形式：有锚点的顺逆计数、整数模运算、状态编码、多对一投影与不同坐标系下的约束。四术数不是独立的统计证人，古文可能同源；形式关系≠历史传承≠自然因果≠预测效验。若同一资料支撑多个项目，保留同一证据身份；跨体系找不相容条件比堆叠同名更重要。可提出“历史上是否存在共享的十二位推步技术”竞争假说，下一证须回到可断代原页、器物和术式上下文；与纯粹普遍模算术相似、后出借名、共享文化词汇等竞争解释并列。

本轮实际JS执行[可复算脚本](research/cross-system-cyclic-3035-r1.js)全部断言通过。未新增古籍原影、正式SRC/见证/传承边、历史案例或实占，未重跑其他仓生产代码；旧证据来源及版本绑定由原仓维护。共同研究总入口见 [索引](../docs/CROSS-SYSTEM-FOUNDATION-INDEX-R1.md)。仅补充跨项目线索，不改各仓权威状态、软件冻结、共同研习、189 OPEN/P0、原NEXT、预注册、第三书或A07优先级。共享引用的远端实际落地与CI须另记，不在此稿预称同步完成。
