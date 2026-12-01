# 大六壬确定性排盘软件 R1｜阶段切换与建设计划
2026-12-01，用户确认《六壬金针》完整共同研习与阶段验收后，接受助手建议：先做完整稳定的确定性排盘研究工具，再共同研习《大六壬指南》及后续古籍。不是放弃读书或提前构建断课预测软件。借鉴《天问》先排盘后考据的工程方法，不改变天问任何代码。以实际提交与测试为准。
## 模块和顺序
|模块|目标|当前|
|---|---|---|
|M01 基础结构|固定地盘、月将加时、四课、合法输入|既有有限底板；本轮三传入口校验合法日柱|
|M02 三传九宗门|版本化分流、来源、条件候选与未裁停止|首版《六壬金针》口径已通过 CI，未裁初传保留条件投影|
|M03 天将与基础标签|昼夜贵人、顺逆、全盘唯一映射、六亲、旬空落空、双遁|已实现《六壬金针》版计算，最新 CI 按实时提交核验|
|M04 时间历法|日柱月建、正时/活时、时区换日、中气换将候选|已实现，内置节气表的首尾以实际有前后节气可核对的日期为准|
|M05 课盘结构分析|十二长生、禄刃、合冲刑害、年命、神煞、明确口径的课体等|限定范围15模块收口验收通过|
|M06 标准课式与研究工具|版本标识、完整字段、未决候选、课例录入复算、差异比较、导出|统一课盘、历法、文件、课例及展示契约已实现；限定范围精确HEAD CI已通过|
|M07 展示及产品化|方形十二宫显式地盘天盘双字天将、四课右至左、三传按已确认布局；桌面自用、测试和打包|限定范围工程验收通过；3.14自用研究构建，物理机另验|
## 验收
每模块规则ID/来源/输入/输出/例外/测试明确；严格区分已实现、版本内确定、待裁、未实现。支持已选干支/月将/占时独立入口，不等待历法才能复算古例。历法须有独立基准、边界日期与时区测试；争议配置独立，未知不补造。全720抽象结构、全部必要天将组合及规则边界穷举；测试非历史频率或效验。对照书例与冻结首答、独立公式和边界反例；CI严格按HEAD。只有各模块稳定、研究复算工具可用并通过整体验收后恢复新书共同顺读。三传首版严格孟仲季，深浅及其他未验证版本不可冒充实现；不强行取全不比。断课辅助、预测权重、案例实证不属于R1。104开放问题、来源权限、私人独立备份保留。未决史证不阻塞无依赖模块。

2026-12-01：M02精确HEAD CI通过；M03已提交天将和支六亲部分，精确CI待核，双遁、两空未实现。

2026-12-01 SOFTWARE-0004：天将与支六亲提交的 CI 已核实通过。双遁、三套六亲与两空计算已接到十二宫及课传投影，见 [实现及验算记录](SOFTWARE-IMPLEMENTATION-0004-DUNGAN-VOID-R1.md)。

2026-12-01 SOFTWARE-0005 实现显式时区、两种换日规则、正时和活时，复核官方节气样本。月建与月将进入下一工作单元。[时间规则和基准](SOFTWARE-IMPLEMENTATION-0005-CIVIL-TIME-R1.md)

2026-12-01 SOFTWARE-0006 实现十二节定月建和十二中气定月将，内置 2024–2027 年 96 条公布节气，支持自带有出处的连续节气表。月将可按本地民用日期换将，也可比较交气时刻候选。[月建、月将和数据覆盖](SOFTWARE-IMPLEMENTATION-0006-SOLAR-MONTHS-R1.md)

2026-12-01 SOFTWARE-0007 实现地支配对、刑向、三支集合、四课盘位参照及日禄定位。继而核算十二长生、日干旺位及书内阴干羊刃两种口径。[地支关系、盘位与日禄](SOFTWARE-IMPLEMENTATION-0007-STRUCTURE-R1.md)

2026-12-01 SOFTWARE-0008 实现五行顺行十二长生和三种盘面参照，提供日干旺位、旺禄与两项书内羊刃候选。[十二长生、日干旺位与羊刃](SOFTWARE-IMPLEMENTATION-0008-LIFECYCLE-R1.md)

2026-12-01 SOFTWARE-0009 实现本命、标准行年与分旬对照法，返回三种盘位及四课、三传出现位置。[本命、行年与盘位](SOFTWARE-IMPLEMENTATION-0009-YEAR-LIFE-R1.md)

2026-12-01 SOFTWARE-0010 实现日德、日支驿马、旬丁、旬首和旬尾位置，保留起算依据、异名及同位空态。[日德、日支驿马与旬遁神煞](SOFTWARE-IMPLEMENTATION-0010-DAY-XUN-SHENSHA-R1.md)

2026-12-01 SOFTWARE-0011 实现太岁岁破、月建及两种月破口径候选、实际月将定位；节气候选逐组重建，缺年支不推定。[岁月历法标记](SOFTWARE-IMPLEMENTATION-0011-CALENDAR-MARKERS-R1.md)

2026-12-01 SOFTWARE-0012 实现月煞生气死气、三种五行关系及八月数字录文异读隔离；支持逐节气候选投影。[月煞生死气](SOFTWARE-IMPLEMENTATION-0012-MONTH-QI-R1.md)

2026-12-01 SOFTWARE-0013 实现年/月/日支驿马及独立天马月表、三合成员与同宫分组，保留缺失输入及月界候选。[驿马与天马](SOFTWARE-IMPLEMENTATION-0013-HORSES-R1.md)

2026-12-01 SOFTWARE-0014 实现游都、鲁都完整表及翠雨歌异法独立候选，乙日疑字留未知。[游都鲁都](SOFTWARE-IMPLEMENTATION-0014-DU-MARKERS-R1.md)

2026-12-01 SOFTWARE-0015 实现月德干与寄宫、天喜、游神季表异法及月季冲突检查。[月德与季煞](SOFTWARE-IMPLEMENTATION-0015-SEASONAL-MARKERS-R1.md)

2026-12-01 SOFTWARE-0016 实现天赦季支、旬遁限定、天赦日及皇恩大赦/皇恩月表独立记录；共享月季校验。[二赦](SOFTWARE-IMPLEMENTATION-0016-PARDON-MARKERS-R1.md)

2026-12-01 SOFTWARE-0017 实现p246五种月季煞、对冲派生、同宫分组及不完整数字异文；复用六破表。[五月季煞](SOFTWARE-IMPLEMENTATION-0017-BINDING-MARKERS-R1.md)

2026-12-01 SOFTWARE-0018 实现岁煞丧门吊客病符，岁破大耗别名及反向敏感性假设。[岁煞](SOFTWARE-IMPLEMENTATION-0018-ANNUAL-MARKERS-R1.md)

2026-12-01 SOFTWARE-0019 实现四时旺衰、季末土旺敏感性假设、天地盘双向生克及长生参照；天将乘旺与日禄分立。[旺衰](SOFTWARE-IMPLEMENTATION-0019-STRENGTH-R1.md)

2026-12-01 SOFTWARE-0020 课体规则覆盖审计及有序三传结构、来源命名、条件投影。[课体基础](SOFTWARE-IMPLEMENTATION-0020-COURSE-FEATURES-R1.md)

2026-12-01 SOFTWARE-0021 实现复合课体条件、干支本体参照、夹克攒眉及旬首尾范围。[复合结构](SOFTWARE-IMPLEMENTATION-0021-COMPOUND-FEATURES-R1.md)

2026-12-01 SOFTWARE-0022 限定范围M05收口测试、机器可读覆盖及同源约束。[验收](SOFTWARE-IMPLEMENTATION-0022-M05-CLOSURE-R1.md)。新HEAD CI为M06入口门槛。

2026-12-01 SOFTWARE-0023 M05验收确认，M06统一课盘、宫位和有序课传引用、同源标记及候选组。[统一课盘](SOFTWARE-IMPLEMENTATION-0023-CHART-RECORD-R1.md)

2026-12-01 SOFTWARE-0024 民用时间统一入口、节气多场景独立课盘及历表指纹。[历法整合](SOFTWARE-IMPLEMENTATION-0024-CIVIL-RECORD-R1.md)

2026-12-01 SOFTWARE-0025 标准课盘JSON保存、严格复算读取及内容摘要。[文件格式](SOFTWARE-IMPLEMENTATION-0025-CHART-FILE-R1.md)

2026-12-01 SOFTWARE-0026 课例复算、来源分离与逐字段差异工具。[复算](SOFTWARE-IMPLEMENTATION-0026-CASE-REPLAY-R1.md)

2026-12-01 SOFTWARE-0027 M06跨入口验收、固定方盘显示契约及CI性能基线。[验收](SOFTWARE-IMPLEMENTATION-0027-M06-CLOSURE-R1.md)

2026-12-01 SOFTWARE-0028 M06 199 tests通过，M07 Tk离线桌面原型及Windows适配器CI提交。[入口及边界](SOFTWARE-IMPLEMENTATION-0028-DESKTOP-R1.md)

2026-12-01 SOFTWARE-0029 上轮 Ubuntu 203/203 与 Windows 4/4 通过。高级输入、正方形布局、真实窗口烟测与截图CI已提交，待新HEAD验证。[范围](SOFTWARE-IMPLEMENTATION-0029-DESKTOP-WINDOW-R1.md)

2026-12-01 SOFTWARE-0030 0029三项CI通过（Ubuntu205、Windows6、双平台实际窗口），截图发现宫位裁切；修复并加入实际尺寸断言。Windows冻结EXE及ZIP解压自测流程提交，新HEAD待核。[范围](SOFTWARE-IMPLEMENTATION-0030-WINDOWS-PACKAGE-R1.md)

2026-12-01 SOFTWARE-0031 0030四项CI通过且实际读取截图和ZIP核验。用户确认工程核心优先；新增自定义历表交换、课盘差异及冻结课例复算入口，待精确HEAD CI。[范围](SOFTWARE-IMPLEMENTATION-0031-RESEARCH-TOOLS-R1.md)

2026-12-01 SOFTWARE-0032 0031四项CI通过（Ubuntu208、Windows9），新增本地自建课例格式、编辑、保存、复算与报告，待新HEAD CI。[范围](SOFTWARE-IMPLEMENTATION-0032-CASE-FILE-R1.md)

2026-12-01 SOFTWARE-0033 0032四项CI通过（Ubuntu214、Windows9），实际ZIP审查发现许可/微软DLL缺口，新增包内许可、原生清单及外部系统运行库策略；冻结R1验收矩阵，待新HEAD验证。[范围](SOFTWARE-IMPLEMENTATION-0033-PACKAGE-AUDIT-R1.md) · [验收矩阵](SOFTWARE-R1-ACCEPTANCE-MATRIX.json)

2026-12-01 SOFTWARE-0034 0033四项CI及实际ZIP许可/原生清单核验通过；统一四类文件原子不覆盖保存、故障与并发测试提交，评估维护运行时待下轮。[范围](SOFTWARE-IMPLEMENTATION-0034-ATOMIC-STORAGE-R1.md)

2026-12-01 SOFTWARE-0035 0034四项CI通过（223全量、Windows7存储），新增独立3.14.10候选及731指纹双向复算、候选EXE测试与许可清单，不发布候选二进制；五项CI待核。[范围](SOFTWARE-IMPLEMENTATION-0035-RUNTIME-PARITY-R1.md)

2026-12-01 SOFTWARE-0036 0035基线四项通过、候选223测试与731指纹双向通过，候选审计错误预设Tk9 DLL名称导致失败；据官方构建修复及补Tcl依赖许可、身份检查，待新CI。[范围](SOFTWARE-IMPLEMENTATION-0036-TK9-CANDIDATE-FIX-R1.md)

2026-12-01 SOFTWARE-0037 0036四项基线成功、候选225/225、731指纹及4 DLL身份通过；旧Tk8许可路径失败，新增精确二进制发行许可绑定及强制身份校验，待CI。[范围](SOFTWARE-IMPLEMENTATION-0037-TK9-LICENSE-BINDING-R1.md)

2026-12-01 SOFTWARE-0038 0037五项全通过（226全量、731指纹、候选冻结EXE），实际证据核验19原生/20许可/45移除/4官方身份，晋升3.14自用构建并新增ZIP严格验收；新HEAD待核。[范围](SOFTWARE-IMPLEMENTATION-0038-RUNTIME-PROMOTION-R1.md)

2026-12-01 SOFTWARE-0039 0038五项CI全部成功，实际ZIP、19原生/20许可及731指纹独立验证；冻结限定范围R1工程基线，详见[最终验收](SOFTWARE-R1-FINAL-ACCEPTANCE-20261201.md)。转入指南版本及合法来源准备，物理机单独验收。
