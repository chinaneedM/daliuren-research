# SESSION-2629 D8｜明末历法宫界变革与现行换将边界审计 R1

2026-12-24，同对话。基线 ba8e543018a232e80a56b45310fe8be9cb3008f8，tree 6ebd6547ffe0377d7aeb087304d77ac3d1d76d12；run51509495142 foundation-records job159187246326 success，R2/R3头树一致，69绑定、2965路径、189 OPEN，NEXT摘要c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4。提交前流程 [{"id":51509495142,"status":"completed","conclusion":"success"}]。本组独立外部检索与固定提交源码阅读；未本地全量复算。

## 一、本轮实际检索证据
- 《明史》卷25天文志一黄赤宫界，电子文本 https://www.xuoda.com/ls/mingshi/2138.htm （turn926768search2），https://simplelits.com/books/classical/classical-00087-%E6%98%8E%E5%8F%B2/25 （turn926768search8）；检索返回明确西法以中气过宫、恒星岁进、宫无定宿，且冬至为星纪宫之例。未目验原叶。这是天文历法变革证据，不是六壬诸流派接受新法的直接证据。
- 《钦定续文献通考》卷211 https://www.shidianguji.com/book/SK1150/chapter/1lbe4fnfne13u （turn926768search10）；https://ctext.org/wiki.pl?chapter=968699&if=en&remap=gb （turn926768search4）；检索摘录引明史及梅文鼎，记明季雨水后三朝过亥。三朝的确切计日方式及适用年代待校，不作恒定延迟。两条同源汇编不算独立理论。
- 《梦溪笔谈》四部丛刊本卷七（turn167602search0）、四库本卷07（turn167602search1）以及通行文本 https://zh.wikisource.org/wiki/夢溪筆談/卷07 （turn167602search3）检索复见太阳过宫与合神分离。梅氏《历算全书》卷五 https://zh.wikisource.org/wiki/歷算全書_(四庫全書本)/卷五 （turn167602search5）检索复见旧历过宫与中气不同。仅本轮检索片段，不声称整篇精读或原图。
- 《元史》卷54四库本 https://zh.wikisource.org/wiki/元史_(四庫全書本)/卷054 （turn238222search0）斗二度七十六分八十五秒；点校本 https://zh.wikisource.org/wiki/元史/卷054 （turn238222search1）作三度；识典NGJ89241199901360921981（turn238222search4）作三度，CADAL01027890（turn238222search5）作二度；《古今图书集成》历法典37（turn238222search6）作二度。另CADAL录文张十五度三十六分六秒，点校本对应候选二十六分（turn238222search3）。均为检索录文，未目验图像与底本谱系，不按多数票校定；暂禁用于历史精确入次计算。

## 二、固定HEAD仓内实际阅读
study/SESSION-0020-JINZHEN-P15-16-MONTH-GENERALS-VS-GUIDE-VOL1-R1.md 第三节明确记金针p16推荐中气当日换新将，不论实际时辰；指南“后”未能唯一确定日或瞬间。此为旧纸本研习档案，非本轮重见纸页。study/SESSION-1207-JINGWEI-MONTH-GENERAL-ACTUAL-TIME-R1.md 记毛氏取时支与历家交节换将独立；study/SESSION-2166-MONTH-GENERAL-HISTORY-AND-HUITIAN-ALMANAC-WITNESS-R1.md 已有神定经、宋史赤黄道界度对照，避免重复计为全新发现。
daliuren/solar_months.py 实际读取：L12–25规则名JINZHEN_R1_SOLAR_MONTHS、黄经每30度月将表及两个边界枚举JINZHEN_LOCAL_CIVIL_DAY、TERM_INSTANT_CANDIDATE；L130–146 resolve_solar_months 默认前者，使用chart_time.local_time.tzinfo转本地民用日，后者比较UTC时刻；月建独立使用节交接时刻。来源表NAOJ_ECO_REKIYOU_2024_2027_JST_MINUTE_R1，容差±1分钟。_choose_branch 在容差窗口保留旧/新候选，若窗口跨本地日期则按日期传播不确定性。未执行代码或测试，不宣称新验收。

## 三、政策修订与理论边界矩阵
2628的现代中气模型C必须拆为C1本地民用日换将（现行默认）与C2交气瞬间候选（现行可选）。A月建合神、B历史宿度日躔仍为研究模型，不改生产软件。假设春分在某本地日22:00、误差±1分钟且不跨日（纯构造非真实历表）：前日23:59 C1/C2均亥；当天00:00、09:00 C1戌/C2亥；当天21:59 C1戌/C2亥或戌；当天22:01及次日00:00均戌。C2端点按源码 at_key < last，故上界归新；C1日期窗口同日则该日归新。此为人工源码逻辑推导，非运行测试；跨午夜容差、DST及历史地方时仍需独立样例。研究重点从三种天文依据细化到四种操作政策，不将日界与黄道坐标混同。

## 四、边界与后续
本轮新增真实公开检索及固定HEAD源码/旧研习记录对照；原图0，正式来源/见证新增0（未去重）。未核定明清六壬流派采纳时间、元史原刻异文、现代术数预测效果；不修改代码、状态及历史NEXT，保留189 OPEN/P0、第三书、预注册、软件冻结。下一组优先定位明清六壬原著明确换将日/时及雨水后三朝的记载，再核对元史原影与旧专题，避免重复扫描。