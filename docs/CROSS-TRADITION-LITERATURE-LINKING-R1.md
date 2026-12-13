# 跨术数文献关联机制 R1

生效：2026-12-13。适用《梅花易数》《大六壬》《命运／天问》（紫微斗数、四柱八字分别独立）及未来明确立项的术数学术项目；不适用《石器时代》。

原则：**文献互通、理论互证、术法独立、效验分别验证。** 以各仓库原有事实源、证据及验收门禁为准。此为共同操作规范及示范关联，不是新的中心数据库、事实源、正式传承图谱或预测系统，不要求全面回填历史批次。

## 1. 触发与处理流程

1. 当前研究遇到跨术数同书、同术语、相似数表/历法、算法、异文、引文或反证时，先明确问题，再用作品异名、繁简字、章节、关键短语和源标识定向查阅相关仓库既有来源、研究批次、问题记录；涉及天问时沿其既有查重及权威政策，不绕过。无需每轮扫描全部仓库，无实质关联不造条目。
2. 固定被引用仓库实际提交、文件路径、来源/问题/批次标识、具体段落或页码；区分作品、版本、实物、数字替身、录文、现代解释。年代分别记录成书/编纂、版刻/抄成、实物、数字化（未知如实标明）；同书不等于同版、同卷或同一证据。旧回执仅供查找，不能代替当前原页核读。
3. 先保存本轮新增证据于发现项目既有批次与来源记录；在相关项目有具体研究用途时，以其既有文档/问题记录写入可追溯链接及本地判断，必要时定向重新核读原始见证。若其他项目正在进行不相干主线，仅作候选线索，不修改其NEXT，不强迫同步。禁止把接收引用记作新增独立见证、已核原页或研究成果。
4. 发现勘误、来源失效或范围改变时，在原项目追加历史记录；对已知依赖作定向影响审计，接收项目独立复核，不静默改写。以原本/公开馆目/合法录文等证据为基础，私人书稿、身份、未授权现代文本和私人课例不得跨仓发布。各仓库独立、安全提交、精确HEAD验证，无法访问/冲突如实记录并暂停相应写入，不宣称全局原子同步或后台监控。

## 2. 关联记录最低字段

在现有研究批次（或适合的现有问题记录）中附可读小节，必要时用与本地schema兼容的结构化字段；不强制改造既有schema、权威manifest、恢复视图或源ID体系。

| 字段 | 内容 |
|---|---|
| 关联身份 | 发现仓库、固定提交、文件、原来源ID/问题ID、定位；接收项目及本地相关记录 |
| 文献身份 | 作品、章卷、版本/实物/数字替身、年代及直接核读层级；缺项标未知 |
| 关系类型 | 同作品/同版本/同实物/同段引文（各自独立）；术语比较、结构相似、明确引用、传承候选、反证或勘误 |
| 比较内容 | 两边具体主张、输入、算法或语义、适用对象、参照及输出；不把仅同名当等价 |
| 证据及边界 | 原始定位、证据级别、依赖/非独立性、反证、替代解释、尚缺证据 |
| 本地处理 | 线索待核、原文相互印证、差异成立、明确引用已证、被反证、受阻等；是否影响本地规则、优先级和验收，默认不改变 |

关系证据分层：作品重合只说明可以共享检索；术语/算法相似只形成比较对象；直接引用、时代及传播链支持时才考虑传承关系；即使传承关系成立，各术法的操作和效验仍需本地独立证明。禁止用现代相似性倒推古代直接师承。严禁跨库自动采纳规则、自动变更排盘或预测功能。共享机械计算也要在各术法自己的输入与边界内验证。

## 3. 首组示范：六虚、孤虚与旬空

此示范为2026-12-13对三个仓库固定提交中已有记录的交叉定位，**本次不是外部原页的新核验**。

- 梅花：[B197 专项记录](https://github.com/chinaneedM/meihua-yishu-research/blob/6e5e0682dcf342d89611e36baf01b4f970add3ef/docs/SIX-VOID-TERMINOLOGY-AND-RESPONSE-COVERAGE-B197.json)、[来源台账](https://github.com/chinaneedM/meihua-yishu-research/blob/6e5e0682dcf342d89611e36baf01b4f970add3ef/docs/SOURCE-REGISTRY-R1.json) 中 MH-S-0053（《五行大义》卷二录文）、MH-S-0336（《周易正义》）、MH-S-0337（《易汉学》）、MH-S-0338（《三命通会》卷十一相关录文），[问题台账](https://github.com/chinaneedM/meihua-yishu-research/blob/6e5e0682dcf342d89611e36baf01b4f970add3ef/docs/OPEN-QUESTIONS-R1.json) MH-Q-0076。B197记录旬内无配干二支与其对冲支的术语区别，但梅花“六虚冲破”的具体触发条件未定；不能以旬空、纳甲六冲或六爻皆阴替代。
- 天问：[历史外部来源登记](https://github.com/chinaneedM/ziwei-bazi-model/blob/0aa7d05cd3ece965650c514cda35bd58ae7ac03b/docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json) 中 EXT-CTEXT-SMTHE-SIKU-V2、EXT-SANMING-NCL-1578-MAIN（《三命通会》卷二录文、1578刻本特定段落），EXT-WIKISOURCE-WUXING-DAYI-GANHE（《五行大义》卷二论干合）。这些是同作品的既有入口，**不是**已证同卷十一孤虚段、同一实物或天问已采用梅花六虚规则；具体段落须重新定向核验。
- 大六壬：[问题台账](https://github.com/chinaneedM/daliuren-research/blob/2b413a0c4954285a976185fbbbc193a579402af1/docs/OPEN-QUESTIONS-R1.json) 中 DLR-OPEN-0030、DLR-OPEN-0041、DLR-OPEN-0121（旬空/落空/虚位等研究问题）。这些是相关术语和应用边界的本地入口，并非已证这些问题与梅花六虚冲破同源，更非同算法。

关联类型：同作品检索线索（梅花—天问）；术语及参照比较候选（梅花—大六壬）。传承边：未证。接收方处理：有对应研究需求时再原文核验；不改变任何现有算法、研究优先级、状态版本或产品门禁。当前示范仅复用已公开记录，不计新来源、原页、案例、效验或历史研究批次。

## 4. 长期协作

未来新增术数学术项目在其独立章程和连续性协议中适配本机制。专题成熟后，可从已有证据记录生成可复审的跨术数文献关联视图或传承研究成果；任何正式图谱须按各项目的权威和证据规范生成，不在本次建立新的中央权威库。每次有实质增量再扩充，不为数量造关联。


## 5. 既有研究资产回溯与首轮存量关联（2026-12-13）

扩展第1、4节：除了随当前问题触发的增量关联，主动分阶段回溯三个项目已有公开研究资产；不要求无差别重做全部历史批次。先建立固定提交的目录与登记覆盖清单，再按作品/异名、版本实物、章节、术语、时间制度、理论、人物/引文、勘误等分层筛查，生成可重现的候选关联视图。优先共享已有原页定位与历史考据，不把同一原页的多次访问计为独立证据。每批记录实际覆盖（包括未扫分片/文件）、匹配规则、候选/排除、待核原页、固定提交及下一段范围；允许同名异书、异名同书、同卷不同段及非匹配。每次续接可在适当独立工作边界推进一段，不阻塞无依赖主线。保留各项目独立权威台账与研究优先级；本文件仅为协作规范及衍生索引，非新权威状态库。

### 首轮范围快照

实际获取下列三个固定提交的递归树（均未截断，计 blob 路径，不等于古籍或独立证据），并读取主来源登记 JSON；天问另读扩展登记清单但未展开所有分片。

| 项目 | 固定提交 | blob 路径 | 主台账记录 |
|---|---|---:|---|
| 梅花 | [4012047](https://github.com/chinaneedM/meihua-yishu-research/commit/401204711959a2369d81a1d7c76990100dc8e1f3) | 472 | 338 sources |
| 六壬 | [0af301a](https://github.com/chinaneedM/daliuren-research/commit/0af301a6c51f6506b5d11d0fec33e489f66b74ab) | 2478 | 98 entries + 3676 external_witnesses |
| 天问 | [7e815be](https://github.com/chinaneedM/ziwei-bazi-model/commit/7e815be462f4379c94ccae1ebb6021c499d61a53) | 8143 | 647 sources；扩展清单383 shards，source_count字段合计1289（未独立验证各分片内容、去重或与主登记重合） |

固定入口：[梅花来源登记](https://github.com/chinaneedM/meihua-yishu-research/blob/401204711959a2369d81a1d7c76990100dc8e1f3/docs/SOURCE-REGISTRY-R1.json)；[六壬来源登记](https://github.com/chinaneedM/daliuren-research/blob/0af301a6c51f6506b5d11d0fec33e489f66b74ab/docs/SOURCE-REGISTRY-R1.json)；[天问主外部来源登记](https://github.com/chinaneedM/ziwei-bazi-model/blob/7e815be462f4379c94ccae1ebb6021c499d61a53/docs/FUSION-CHART-HISTORICAL-PROVENANCE-EXTERNAL-SOURCE-REGISTRY-R1.json)及[扩展清单](https://github.com/chinaneedM/ziwei-bazi-model/blob/7e815be462f4379c94ccae1ebb6021c499d61a53/docs/FUSION-CHART-HISTORICAL-PROVENANCE-SOURCE-REGISTRY-EXTENSIONS-R1.json)。

### 首批存量定位

对主登记的 title/work_title/provider 字段作选择性繁简题名正则筛查，再从返回题名选取明确入口。下表为示例 ID，不是命中全表、同版本认定、原页重核或传承证明；空项表示本轮未列入。注意排除《南明史稿》《宋史纪事本末》等非同作品的子串误命中。下列关系在题名层级，不增加独立见证或效验。

| 作品 | 梅花 | 六壬 | 天问 | 下一步比较边界 |
|---|---|---|---|---|
| 五行大义 | MH-S-0019, 0053, 0116 | DLR-SRC-0008, DLR-WIT-WEB-0022 | EXT-WIKISOURCE-WUXING-DAYI-GANHE | 卷二生死所、干合、孤虚分段；卷一影像另计 |
| 三命通会 | MH-S-0020, 0338 | — | EXT-CTEXT-SMTHE-SIKU-V2, EXT-CTEXT-SANMING-V2-SEASONS | 卷二月令/四时，卷十一孤虚不可混 |
| 协纪辨方书 | MH-S-0187 | — | EXT-WIKISOURCE-XIEJI-BIANFANG-FEILIAN, EXT-WIKISOURCE-XIEJI-BIANFANG-JIESHEN | 卷二与卷三/五的不同条文 |
| 元史 | MH-S-0129, 0131, 0132 | — | EXT-YUANSHI-V55-SHOUSHI-JIUFU-LOCALITY, EXT-WIKISOURCE-YUANSHI-V54-SHOUSHI-QICE | 授时历卷52、54、55，昼夜刻、九服地方校准、节气计算 |
| 宋史 | MH-S-0075, 0141, 0143 | DLR-SRC-0060, 0068, 0078 | EXT-WIKIMEDIA-SONGSHI-V76-HUANGYOU-ARROW-THRESHOLD, EXT-WIKISOURCE-SONGSHI-V75-DAILY-SUNRISE-LEAK-FORMULAE | 皇祐漏刻与观天历、人物/官制史料分开；非同卷即互证 |
| 明史 | — | DLR-WIT-0209, DLR-WIT-0879 | EXT-CTEXT-MINGSHI-DATONG-CALENDAR, EXT-WIKISOURCE-MINGSHI-V35-DATONG-TIME | 明代历法与案例年代、职官史料 |
| 四库全书总目 | MH-S-0012, 0013, 0316 | DLR-SRC-0029, DLR-WIT-0012 | EXT-SHIDIAN-SIKU-LUOJING-DINGMENZHEN-CATALOG, EXT-WIKISOURCE-SIKU-ZONGMU-V107-GUANLI-KELOU-GEOGRAPHIC-CALIBRATION | 分类、著录、作者/版本判断；各提要不得互代 |
| 古今图书集成 | MH-S-0137, 0146, 0160 | DLR-SRC-0027, DLR-WIT-0616 | EXT-SHIDIAN-GUJIN-TUSHU-JICHENG-V597-SANMING-REUSE-CONTROL | 历法典及艺术典卷703、718、597等；汇编引文可能同源 |

下一段存量工作：先从五行大义、三命通会、宋史/元史历法专题形成章段交叉定位，再针对天问扩展清单的相关分片和六壬公开研究文件目录追查；随后按阴阳五行/旺衰、历法与时间、干支神煞、易象及术语、人物与传承等队列逐步覆盖，记录负匹配与遗漏。只有直接核读支持才升级关联关系。首轮没有外部原页核验、没有逐文件读取11093个路径、没有展开383分片、没有修改算法/软件、没有新增历史研究批次；各项目原NEXT保留。私人资料及可识别信息不得进入公共衍生索引。

