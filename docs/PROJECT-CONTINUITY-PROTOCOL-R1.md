# 大六壬项目连续性协议 R1

## 续接简读入口（2026-12-01）

自2026-12-06起，先读[项目连续性与上下文治理 R2](PROJECT-CONTINUITY-PROTOCOL-R2.md)；其只补充取数、验证与恢复方式，以下原有学术、隐私、软件及出版约束继续生效。R2回执未经精确HEAD验收时，仍用下列权威原件恢复。

**CHAT R2.3紧凑入口（2026-12-11）**：首次调用即使用 `fetch_file(start_line=1,end_line=16)` 或在工具层截取1–16行，禁止先打印全文再解释压缩；R2同理1–18行。工具定义仅精确匹配必要名称，不遍历目录输出；CI回执先解析再投影，不输出原日志。初始仅向模型返回本文件第1–16行及R2第1–18行；遇跨术数文献关联时按 [跨术数文献关联机制 R1](CROSS-TRADITION-LITERATURE-LINKING-R1.md) 定向读取；其余全文在工具层读取并核验，按绑定blob变更、冲突和实际研究依赖增量提取。不可把整份协议、状态、来源台账、tree、工具目录作为常规输出。先验精确HEAD回执；原始NEXT完整保留，按回执长度、全文/尾部摘要及首行匹配验证，禁止用单一历史分隔符split后无条件输出。任一验证失败仅返回错误和有界窗口，按R1回退核查；所有旧约束仍有效。

1. 从 GitHub 重新定位 `main` 的 HEAD 和 tree，检查近期提交、开放 PR 及该 HEAD 的 Actions。提交变化时检查实际差异及依赖。正文仍可调取且 Git blob 相同的材料可复用。
2. 以同一提交的状态、问题台账、共同研习方法和原 R1 要求文件恢复。在 WORK 可运行 `python scripts/verify_project_state.py --resume-head <完整SHA>`。它核对树中全部工作路径和所有开放问题身份，只输出当前工作单元、下一步、共同顺读及独立复读的来源、当前会话路径与全部 P0，结果不写入仓库。CI 另查 GitHub。在 CHAT 可按相同字段于工具层读取精确 blob，预算不足时分页。
3. 分别核对共同顺读和助手独立复读。共同顺读以状态标记及《共同研习方法》读者确认原文为据，独立复读以状态最后工作单元、当轮标记、对应会话和 NEXT 交叉确认。旧日志开头的 `[object Object]` 只是占位符。按实际任务读相关未决问题，保留所有开放条目，私人原页仅在授权渠道按需回读。
4. 文件为空、树中缺件、旧摘要失效或 CI 缺失时，按精确 tree 重取同一 blob、必要正文和对应会话，再判断可推进范围。此前沿、证据和隐私规则沿用下文。按既有规范保存实际成果及下一步，启动语继续兼容。

<!-- DALIUREN-RESUME-ENTRY-END -->

## 事实源

**GitHub 远端最新状态为唯一项目进度事实源**，旧聊天和记忆只能作为线索。仓库：`chinaneedM/daliuren-research`，当前默认开发分支 `main`；如之后调整，必须在仓库协议和状态中明确更新。

## 每次对话启动强制步骤

1. 读取远端仓库元数据、当前分支及实时 HEAD SHA、tree SHA。
2. 读取近期提交、未合并 PR、Actions；精确比对 Actions 的 `head_sha` 与实时 HEAD。未运行、无权限、部分检查或失败均不得称“完整验收通过”。
3. 读取本协议及 `docs/PROJECT-CURRENT-STATE-R1.json`。
4. 读取 `docs/PROJECT-CHARTER-R1.md`、`docs/RESEARCH-ROADMAP-R1.md`、`docs/SOFTWARE-ARCHITECTURE-R1.md` 和 `docs/DIGITAL-SOURCE-POLICY-R1.md`。
5. 读取 `docs/SOURCE-REGISTRY-R1.json`、`docs/OPEN-QUESTIONS-R1.json` 以及当前状态指定的工作文件。
6. 与远端最近提交交叉检查未记录的新进展，发现矛盾先核查，之后从最高优先级未完成事项继续；受限事项不应无限期阻塞其他主线。

## 共同研习主线（2026-11-18明确）

用户意图是双方**逐章、逐段完整学完《六壬金针》**：一面让已有大六壬基础的用户深化理解，一面让项目逐步累积完整、可复核的术理知识，为《天问》和未来其他独立术数的研究**方法**积累经验。绝不能将该目的缩减为“只研究足以写排盘软件的核心知识点”。每次先恢复**当前读到的原书页码/段落/未决疑问**；不擅自跳过基础段落；论证深浅视争议而定，不使单点考据无限阻断整书学习。逐段私有笔记与公开研究摘要分开，现代著作全文和用户手写笔记不提交公开仓库。术数之间只复用可检验的通用方法或程序基础，不混用不同传统的术理。

## 按卷循环复读（2026-11-24 读者确认）

每完成一整卷共同研习，须依 `docs/JOINT-STUDY-METHOD-R1.md` 的按卷循环复读规范重新审读原页，结合新学知识审查旧结论、条件、反例、课例计算及跨章关系；整书完成后再作全书综合复审。独立复读与双方共同学习进度分开，记录真实可访问范围，不以旧笔记代替原书，不把未经验证的新假说视为古法。复读不无限阻塞顺序研习。

## 研究边界

- 先学科广度和总体框架，后做个别版本的深度辨字；保留旧深度工作，避免重复采集。
- 所有来源明确区分作品、作者、版本、实物、数字影像、目录、OCR、网络文本和现代解释；目录和 OCR 不得直接裁决原字。
- 文本不同不必等于术理不同；术语相同也不必为同一算法。断法候选按书和流派独立记录。
- 不拿计算结果反推残缺古籍原字；不以相关性推断历史继承关系。
- 软件起课核心、断课解释层、历史考据层、经验验证层分开；跨项目代码复用必须另行测试。
- 网络可下载 ≠ 有权在公开仓库再发布；未经许可的现代书籍不存全文，保存合法链接、书目与独立整理的研究成果。
- 无用户明确批准，不付款、不使用付费云计算、不改安全凭证和账号管理设置。

## 正向记录与纠错

重大研究批次应登记来源和访问限制、已核实事实、候选与未决、测试、下一步，并同步状态 JSON、来源和问题台账；旧错误用带理由的追加勘误，不静默消除历史。CI 仅能证明其覆盖范围内的检查通过，不能代替原典核验或断课验证。

`docs/PROJECT-CURRENT-STATE-R1.json` **不得存储声称为当前 HEAD 的固定 SHA**，因为任何状态提交都会改变 HEAD；动态 SHA 必须在每次会话开始时现场读取。

## 中断恢复

以远端提交、状态、来源登记、问题台账和确切工作文件重建项目。未提交的聊天推理不算完成。禁止根据旧对话的 SHA 直接在远端写入。

## 固定新对话语句

```text
继续《大六壬》项目。仓库 chinaneedM/daliuren-research。
按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 启动，以 GitHub 远端最新状态为唯一事实源。
重新读取远端 HEAD、tree、最新提交、Actions、docs/PROJECT-CURRENT-STATE-R1.json
及协议指定的工作文件，然后从最高优先级未完成事项继续推进。
```

## 2026-11-24 — Compact restart and layered recovery (R1 compatible, user-authorized)

The repository remains the sole authoritative project state; a new chat, model upgrade or context cutoff does not alter it. The canonical short restart is sufficient. This section supersedes earlier startup wording **only for loading/presentation of context and redundant retrieval**, not project goals, evidence standards, verification gates, source access/copyright rules, scope, approval requirements or publication safety.

1. Resolve the named repository and its configured work branch from fresh remote metadata; pin reads to the newly discovered HEAD/tree. Inspect recent commits and relevant open PRs (including their base/head and unresolved status), exact-HEAD Actions with pagination when needed, and changes since the recorded substantive milestone. Do not confuse another branch's CI, queued checks, or chat recollection with accepted work. Recover failed/incomplete publication before proceeding where material. A stale or contradictory state is a reason to reconcile, not guess.
2. Read this protocol, the designated authoritative state and current governing policies. Recover objectives, invariants, active work, next deliverable, unresolved blockers and required source/acceptance gates. Large JSON/MD and archives may be read, parsed, searched and cross-checked **in the tool layer**, exposing only the exact fields/sections material to the current decision; a path listing, a truncated response, or an empty file read is not evidence that file content was read. Retrieve exact Git blobs or a clean exact-HEAD checkout when ordinary reads fail. Preserve provenance and verify completeness of any claim that requires exhaustive coverage. Never assume an omitted detail is absent.
3. Resolve all required current paths against the live tree; load the relevant current evidence, latest handoff, tests and dependencies. Historical completed files remain available and are opened on demand, not all injected into model context each restart. Expand to the full source or broader archive when a conflict, change, omission risk, unknown dependency or user request makes it necessary. Required risk/CI/evidence audits still apply; optimize execution and output, not truth criteria.
4. Execute the highest material unfinished task directly; don't spend the session re-summarizing history or creating duplicate handoff documents. Use compact status reporting. Respect current user priority and project scope. Reuse existing indices/tools and avoid speculative complexity.
5. At each meaningful work-unit boundary, preserve the actual result, source/evidence references, correction history, remaining gaps and concrete NEXT in existing canonical state/batch files, commit safely and verify remote publication/CI as required. A long task may use an early durable checkpoint; unfinished work must be explicitly marked. Keep summaries distinct from source evidence. Do not depend on a final chat summary being possible near the context limit. On interruption, reconstruct from the remote rather than asserting uncommitted chat work. Any optimization or model upgrade is permission to improve analysis, not to bypass rules or change previously accepted project scope.

Do not add a second competing state database or cache a claimed live HEAD in a committed state file. If access or verification is incomplete, state the precise boundary and continue only safe, non-conflicting work. Recheck the branch before writing; use non-destructive updates.

### 大六壬 adaptation
Always recover `docs/PROJECT-CURRENT-STATE-R1.json` (including distinct joint-reading and assistant-review frontiers), `docs/JOINT-STUDY-METHOD-R1.md`, `docs/LONG-TERM-RESEARCH-VISION-R1.md`, charter, roadmap, architecture, digital-source policy, source registry and open-questions ledger. Resolve every `current_work_files` entry against the pinned tree. That growing list includes historical sessions and code; it is an inventory, not an instruction to emit all prior sessions in each conversation. Read the current page/section's sessions, recent follow-ups, applicable open issues and original private printed pages for new reading; retrieve older notes/code when relevant. Continue full-page/condition coverage, end-of-volume spiral review, independent correction and evidence separation. Do not infer private original-page access from a repository summary. No change to book frontier or software scope.

Canonical restart:
```text
继续《大六壬》项目：chinaneedM/daliuren-research，main。按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 的远端最新规范恢复并继续推进。
```


## 2026-11-26 三层循环研习细化（读者确认）

依 `docs/JOINT-STUDY-METHOD-R1.md` 的“三层循环研习与掌握门槛”执行：小节完整初读与即时复核（通常1—2轮）；整卷共同学习完成后系统复读（累计4—5轮为参考）；整书完成后综合复审；重大问题随时专项研究。次数不是硬性验收或预测准确率指标。真实原页覆盖、双方讨论、课例复算、术理掌握、文献与效验分别记录；保留未决问题，不阻塞不依赖该问题的顺序学习。此补充不改变精简启动语、研究范围、来源约束及软件边界。


## 2026-11-26 累计全文复读补充（读者确认）
在既有三层循环框架中增设累计原文审计环节，执行细节见 JOINT-STUDY-METHOD-R1.md 最新“累计全文复读层”。每卷完成本卷复读后，对导论及截至本卷所有原页实际逐词逐句复读，记录每批确见完整页及缺口，再综合重建；专项或总结联动不能替代原页覆盖。0093–0097保存为既有跨卷专项；C1以0098开始5/106，后续实际状态以状态文件与批次档案为准。启动语不变。不得发布受限照片/正文/私人标识，双方讨论与独立复读分账。


## 2026-11-26 私人原页恢复与双库规范（读者授权）
公开仓库仍是研究进度唯一事实源，不存现代著作原页、私人批注、私人Drive URL/ID、ChatGPT文件ID或账户信息。私人原始资料独立使用用户Drive中名称可检索的 DLR-SOURCES-R1 根目录、DLR-SRC编号书目目录，分原页影像实际文件和原页定位索引。优先按原页编号定位；如只有索引，按私有文件ID实际读取历史Library图片；若按书名检索失败，按原始上传日期过滤图片元数据，再逐张核对印刷页码（随机文件名通常无书名/页号）。直接读取原图后才计C1覆盖，不因旧笔记或索引存在计数。原始文件迁入Drive必须具备授权原始字节及目标私有权限、上传成功、重新读取图像并核页，分别标记“历史已读、可重新打开、定位已登记、实际备份已核验”；没有原始字节或跨工具传输能力不得称已备份，不公开链接、不变更共享权限、不收费。SESSION-0104已在私有目录登记p21–24的实际Library定位，暂未复制原始字节。今后原图入库优先归档及校验，再研习；既有照片先尽量定位，非必要不请求读者重拍。启动语、学习及生产范围不变。


## 2026-11-26 资料架构过渡决策（读者确认）
CHAT 为高频主工作模式；不因存储问题强制切换Work，不新增付费服务，不承诺任何第三方无限额度。按权利分类：明确公版或开放授权且具体数字版本允许再利用的资料可公开GitHub，现代受限原页保留私人来源。现有Drive仅作私有定位及有条件备份；不做无必要批量迁移，每批按需读原页，不重复加载整个资料库。保留原始文件与索引可迁移性；只有验证CHAT可调用、额外额度/费用、权限、可迁移性及真实读回的新方案才考虑替代。当前方案非永久最优，研究主线不等待架构完美。未核实版权或实际原始字节不得宣称公开许可或备份完成。


## 2026-11-26 累计知识重建五批及掌握检验（读者确认）
C1累计原页完整106/106后，依JOINT-STUDY-METHOD-R1最新补充及SESSION-0129总纲开展五批知识重建；以状态文件为唯一批次进度。独立掌握检验在重建末端进行，先固定题目/规则/评价再作答和核查，不虚称严格盲测或预测验证。复读次数不作硬性验收，卷三仍按共同研习断点及实际原页进入。无生产范围、隐私、费用或启动语变化。

## 2026-11-27 未来教学著作表达规范（读者明确要求）
恢复项目时，同时遵守 JOINT-STUDY-METHOD-R1.md 最新“未来教学著作的通俗表达与严谨性”及 LONG-TERM-RESEARCH-VISION-R1.md 对应原则：先现代白话与可复现结构，再传统名称和出处；首次定义术语，分清条件、例外、证据及未决；通俗但不省略研究。此为长期规范，当前仍沿原研习断点工作，不提前启动著作编写。


## 2026-11-29 古今差异与现代思考（读者确认）
每轮恢复并执行 JOINT-STUDY-METHOD-R1.md 最新“传统类象的现代适配与信息分辨能力”及 LONG-TERM-RESEARCH-VISION-R1.md 对应原则；适用于所有占类，原典、现代假说及独立验证分账。不改变精简启动语、顺读优先级及生产边界。

## 2026-11-29 全占类覆盖与教材校验（读者确认）
恢复时执行 JOINT-STUDY-METHOD-R1.md 最新“全占类覆盖与未来教材质量门槛”及 LONG-TERM-RESEARCH-VISION-R1.md 对应条款。以原页、版本、历日、课盘复算、事前断语与反馈、证据去重、勘误和实际核查为准，亦审查自身既有记录；未来占类候选持续扩充，不以《六壬金针》为全学科目录，不改变当前0433复读断点、生产范围或启动语。

## 2026-12-01 软件建设优先级（读者确认）

确定性算法正确、功能完整、工程稳定、规则可独立扩展与可复算优先；现阶段展示层只保证真实信息完整、清晰及基本操作，不提前投入视觉美化。发现影响信息准确性或运行的缺陷仍须及时修复。后续典籍新规则以版本候选扩展，不改动已验证规则而无证据与回归测试。保持计算、历法、规则、数据和展示层独立；软件R1不等同断课或预测验证。原定启动语及研习恢复边界不变。


## 2026-12-01 后续典籍网络自主取源（读者提出，助手认可）

读者明确提出后续不再拍摄实体书，全部后续内容由助手自行在网上获取，以提高研习效率。助手认可并立即调整执行。此项覆盖此前以读者继续提供实体原页、绑定其华龄印次作为后续正文研习前置条件的安排；已学《六壬金针》、已取得的私人照片、历史记录及隐私规则保持不变。不再主动要求读者拍摄封面、版权页、目录、正文或补拍疑点。读者自主提供资料时仍可作为额外见证，但不作依赖。共同研习、顺序完整性、小节/整卷/全书多轮复读、条件与反例、可复算软件和古今差异等标准不变。

优先公开馆藏原版影像及合法可访问的公版原文，择版本明确、卷次可定位、可持续查阅且实际读取的见证作为每本书的主线；相同题名不等于同版。其次以有版本出处的转录作辅助，底本不明的录文、OCR及目录只能在各自证据等级内使用；跨版本接续必须明确记录边界及缺漏，不把其他版本的页码冒充主本。资料暂缺或受访问限制时，先找其他合法见证，确实无法获得则登记未读范围与后续任务，推进独立可核的内容，不伪称已读、不购买、不绕过访问限制、不公开上传无授权全文。原页复读可由网络影像直接完成，记录印页/卷次及影像页码，正文与旧摘要分开。具备合法访问不等于具备公开再分发权。

《大六壬指南》立即采用国家图书馆馆藏1925文明书局本五卷扫描为当前优先主线候选，既有0543–0545原页核验有效；在0546开始正式顺读时核实实际所读卷一首叶及后续影像，明确主本页码与读取范围。用户华龄现代整理本的具体印次保留未决，不再是阻塞条件；已恢复的私人p1仅为比较见证。1652/1712/1790等版本考据继续并行，不把1925本称为最早、最善或唯一正确版本。若主本不可持续访问，按证据规范明确改用其他合法网络版本。

原启动语不变，冻结软件R1及104开放问题不变；本政策不计新的原页核读或共同顺读完成数。


## 2026-12-01 跨典籍对比研习（读者确认）
后续每部典籍均按其自身顺序完整研习，同时执行 JOINT-STUDY-METHOD-R1.md 最新“跨典籍对比研习与教学次序优化”及 LONG-TERM-RESEARCH-VISION-R1.md 对应条款。新主题主动检索既有同主题档案，识别一致、补充、差异、矛盾、尚无证据及教学编排；对重大差异核各自版本原文、适用条件、反例与计算影响。不得以首学书为真值、以古籍年代或数量直接裁决术理、以教材目录替代实际算法优先级。阶段复读兼作跨书联动，沿既有来源登记、问题台账与知识索引累计，不重复建设第二套状态库。不改变当前0557顺读断点、冻结软件R1、证据/隐私边界或启动语。


## 2026-12-03 案例真实性与教材学术诚信（读者明确要求）
读者根据两书研习中历日、排盘、事件及反馈疑点，明确要求未来自编教材必须严谨，不容虚构现实案例、伪造反馈或掩盖错误；对古籍作者动机保持疑问，不预断造假。每轮恢复须执行 JOINT-STUDY-METHOD-R1 最新“案例真实性分层与教材学术诚信”及 LONG-TERM-RESEARCH-VISION-R1 相应原则。原文、复算、历史事实、事前记录、解释有效性分轴；资料不足明示，不以局部吻合补全整案。既有历史案例仍按原序研习，疑点不等于造假，不启动教材写作或自动断课，不改变 SESSION-0715 完成/0716 NEXT、软件冻结、问题数、隐私、费用及启动语。此政策不计新原页或实证。


## 2026-12-03 跨术数共同方法与学术成果愿景（读者提出）
读者认可案例真实性与学术诚信方法适用于现在及未来学习的所有术数，并提出未来共同编写多部教材、整理研究论文并尝试发表以贡献学术发展。此为跨学科长期研究愿景；每轮恢复同时遵守 LONG-TERM-RESEARCH-VISION-R1 的“跨术数共同方法与学术发表愿景”及 JOINT-STUDY-METHOD-R1 对应成果准备原则。统一证据、研究与出版规范，保持各术数理论、规则、软件核心和实证结论独立。当前仍按 SESSION-0716 NEXT 顺读，不提前启动写书、投稿、预测实验或其他术数立项；本仓库仅记录愿景，不直接改写天问或其他仓库。论文主题与期刊、实验、作者资格、费用等须在具体成果阶段另行确定。无新增原页、效验、已完成论文或出版结论。


## 2026-12-08｜研究质量优先与扩量验收（读者明确要求）
准确性、思考深度、原文完整性、可复核性是扩量的前置门槛；单轮单元数与可观测耗时不代表质量或内部思考程度，CI只能证明所覆盖的工程检查。优化冗余取数、上下文、并行和保存，不缩减原典精读、条件/例外审查、反例、跨书对照、独立复算及纠错。每项成果保留实际证据窗口、原文与推论边界、适用条件和未决；定量结果明确参照和枚举域，必要时以独立实现或手算复验。严禁拆分同一证据凑数，复读、审计、新研究、勘误、受阻项分别统计；没有独立增量的重复核查不计新研究。近期扩量后主动选高风险及不同类型成果做逆向抽检（原图、源内上下文、版本、复算、反例、结果分账），发现错误或材料缺口先追加勘误并追查依赖，不静默改写旧证据。未覆盖全部批次不能宣称整体质量验收；任何实质疑问不因CI成功消除。暂停继续扩大8–12试行区间，先积累至少三个同类质量审计批次及实质证据，若发现条件遗漏或计算差异，必要时减少工作量并回查相关记录，不设数字硬下限；待质量门槛有证据支持才自主恢复扩量。原软件冻结、学术诚信、隐私、零付费及启动语不变；不承诺固定思考时间、后台工作或普遍预测准确率。

## 2026-12-09｜学术发表视角常态化（读者确认）

每轮恢复执行 LONG-TERM-RESEARCH-VISION-R1 的“六门术数长期研究与正式学术发表”及 JOINT-STUDY-METHOD-R1 的“日常研究的论文候选识别与证据门槛”。在既有实际研习/考据中发现有价值的问题时增量登记于现有SESSION及适用问题台账，不为发文额外虚增工作单元，不强行将每一发现变成论文，不阻塞主线。共同研究愿景覆盖紫微斗数、四柱八字、大六壬及未来梅花易数、面相学、风水学，规则与证据各自独立。此次只修改本仓库长期规范和状态注记，不跨仓库写入、不启动后三门、正式写书、投稿或实验；不购买论文和头衔，保留零付费、隐私、软件冻结、原始断点与启动语。

## 2026-12-09｜学术辅助分工与表达质量

每轮恢复遵守 JOINT-STUDY-METHOD-R1 最新“研究价值筛选、作者实质参与与写作审校”，主动识别有研究潜力的实质发现，辅助读者逐渐学习论文方法，不把内部候选结构或AI分析直接当正式人类原创投稿。改进实际表达质量而非规避AI检测或隐瞒使用。具体发表前复核目标刊物、AI使用边界及来源、作者责任和披露，必要时邀请具相应专业能力的真人研究者独立审查。既有研究断点、软件冻结、零付费、隐私和各学科独立性不变。

## 2026-12-09｜跨项目适用边界

2026-12-09 用户明确：论文及著作成果准备、学术价值筛选、研究辅助分工、作者责任与学术诚信是《命运／天问》《大六壬》及未来所有新增学术研究项目的通用原则，不仅限于已列六门术数；《石器时代》游戏重构项目明确排除。未来学术项目在自身立项时写入章程及连续性规范，按具体领域调整方法，保持学科及各仓库证据、规则和研究范围独立。
每轮沿原研究主线执行已经确立的学术成果准备和作者责任规范，不因通用原则而合并学科或提前开始正式投稿；《石器时代》不写入此规范。

## 2026-12-09｜四项目持续复审与迭代 R1（用户确认）

- 在推进新成果的同时保留回头审视机制：每次续接识别新证据、已知缺陷或能力/方法实质变化；每完成章节、专题、模块或重要里程碑进行适用的阶段复审；阶段间利用既有批次审计按风险安排回查，出版、发表或发布前作范围内综合复审。模型升级是复审候选触发条件，而非自动证明旧结论错误、新结论正确或已完成复审；优先回查曾受能力、资料、工具限制及高风险、争议、反复返工的成果。不要承诺自动感知所有模型升级或对话外执行。
- 复审对象包括理论、原始证据与来源依赖、数据/计算、程序/功能、论证与文字、图表/设计、交互与工作方法。明确对象、旧版本/证据、触发理由、实际核查范围、差异、反证及验证方法，区分保持、纠正、补充、候选/受阻和无需改动；沿现有批次、问题及版本记录保存，不另建权威状态库。实质纠错须回查受影响依赖、独立验证并走原验收门禁；不静默改写历史，不以重绘美化替代实质证据，不按版本号或耗时推断正确性。保留原稿/原数据、历史版本、原失败记录及来源边界；不为复审计数而重复劳动，不无差别返工，不阻塞不依赖该问题的当前主线。
- 学术成果图文并重：采用清晰现代学术视觉为主、适度传统文化元素为辅，助手主导文字图解、配色/符号/字体/版式一致性及可编辑矢量资源；按内容需要使用结构图、流程图、时间轴与表格等，实际检查数值、爻位/方位、图文一致、图注、来源、版权、可读性及灰度/印刷辨识。原始图像和改绘分开；图表不得美化为虚假确定性。论文服从目标刊物和作者责任规范。随证据、知识和实际能力改进复审文字和图形，不为审美改写史实。具体资源在实际研究需要时增量形成，非本政策已完成设计或出版。
- 本规范适用于四个长期项目的通用复审思想；学术著作及发表条款仅适用于学术项目，游戏项目按原玩法、资产和工程验收约束独立适配。既有授权、隐私、零付费、各仓库独立、来源、原子发布/CI及质量门禁不减；不改变当前实质NEXT、软件冻结、状态版本或启动语。政策更新不计作新研究成果。

本项目适配：复用原有逐节、整卷、整书复读和跨书审查机制，区分共同研习与独立复读；冻结软件仅按既有重开门禁处理。

## 2026-12-11｜主动问题发现、地域与时代依赖性及普适性审查（跨术数，用户确认）

每轮研究从实际文献、规则、古例或实现主动发现异常、隐含前提、反例及自身既有结论的缺陷；不为凑数制造问题。按规则而非整门术数笼统分类，区别抽象数学/符号结构、天体与地球物理、地方日照/气候/物候、历法及测时报时制度、社会文化/价值判断、解释与经验效验。原文成立于某语境不等于普适；自然现象成立也不证明术数预测有效。质疑古籍与自身假说采用相同证据门槛。

对于实质问题，在既有问题台账或研究批次记录来源、时代/地域/观察者及适用条件、竞争解释、反证、可区分的检验设计、实际核验及未决；按需比较同一物理时刻的经纬度、地方时、标准时、日照与季节，明确地理真方向、观察者参照、天文坐标和抽象盘位的区别。南北半球反转、热带/极区边界、地域物候、古今社会制度等仅为候选审查方向；禁止未经历史证据与独立验证自动反转方位、季节、月令或改排盘。数理自洽不证明预测准确，历史事实、排盘复算与前瞻效验分轴；先定输入、竞争规则和结果标准，再检验，保留失败及不可判别情况。发现反证时按既有勘误及回归门禁复审受影响成果。

适用于《梅花易数》《命运／天问》《大六壬》及未来术数学术项目，统一研究方法而不合并或移植具体术理。大六壬适配：分别研究月将、中气、占时/活时、昼夜贵人、方位与旺衰的历史参照及适用范围；不得因地域假说改变既有课式、月将、贵人或冻结软件。沿原有 SESSION、问题台账、知识索引及来源规范逐项落实，不另建状态库，不挤占无依赖主线，不启动预测实验、投稿或收费。原 NEXT、状态版本、软件冻结、证据与隐私门禁及启动语保持不变。政策文字不计新研习或效验。

## 2026-12-12｜古法完整传承、现代适用性与理解导向教学（跨术数，用户确认）

统一适用于《梅花易数》《大六壬》《命运／天问》及未来术数研究项目，不适用于《石器时代》。完整保留所用传本的古法、异文与未明处，遵守版权及隐私；不得因现代适用性不足删除古法或把改法混作古法。逐规则标注古今兼容（仅输入/结构）、条件适用、需要现代化、历史参考、尚未确定，明确时代、地域、输入及环境条件、现代变化、替代候选、反例与验证状态。可执行性不等于预测效验，不因传统权威或现代流行默认正确。

教学目标为知其然、知其源、知其所以然、知其用、知其限、知其变、知其疑；依所解决问题、原规则、来源、形成背景、操作推导、适用条件、反例、古今差异与未决组织，区分可证原因、竞争解释、未知，不为解释完整性虚构因果。口诀仅作记忆和检索工具；学习检查重独立推导、识别何时用与不用、辨别变体和说明不确定性。教学演算、历史案例与前瞻效验分离。章节及出版复审检查可追溯、可理解、可推导及适用边界。未来立项纳入各自协议；不直接移植不同术数的具体规则，不提前启动正式出版或预测实验。

大六壬适配：九宗门、月将占时、贵人、神煞、类象及分类占均逐规则执行；先尊重传本与课式差异，再说明取课传逻辑、例外及现代适用性。沿既有SESSION、共同研习方法与台账落实。保留冻结软件、现有NEXT、状态版本、隐私、费用及质量门禁，不计为新研习成果。

## 2026-12-13｜跨术数文献关联机制 R1（用户确认）

按 [跨术数文献关联机制 R1](CROSS-TRADITION-LITERATURE-LINKING-R1.md) 执行：文献互通、理论互证、术法独立、效验分别验证。遇实际关联时定向查阅其他术数仓库现有公开记录，以固定提交、来源ID及章卷/页码定位；区分同作品、同版本/实物、术语或算法相似、直接引文及已证传承。关联按本地现有批次与问题记录保存，不重复计证，不把旧回执当本轮原页，不自动移植算法，不建立额外权威状态库。勘误时定向审查已知依赖；无关主线不受阻。适用于三个术数项目及未来独立术数学术项目，排除游戏项目。

大六壬：沿既有SESSION、来源台账、问题台账和知识索引登记；旬空、落空及天空虚位等各保留本术规则及参照。既有共同研习、H76等实质NEXT、P0/OPEN、软件冻结及第三书门禁不变。本次仅政策与示范关联，不计实质研究批次，不修改现有权威状态、来源台账、问题台账、代码或算法，不新增后台监控、付费或公开私人资料。
