# 大六壬｜固定续接入口 R3（2026-12-14）

继续《大六壬》项目：chinaneedM/daliuren-research，main。按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 的远端最新规范恢复并继续推进。

<!-- DALIUREN-ACTION -->
用户已明确恢复正常研究，从研究 NEXT 续做；治理随实际任务观测，软件原冻结及学术门禁不变。多组任务先定交付目标和备选。每组保存后，若只差一句“继续”就能推进本轮目标，立即接做。等验收时先做独立项。收尾说清实效和停因，不凑时长。
<!-- DALIUREN-ACTION-END -->
跨术数图式考据及软件设计共用[图式研究原则 R1](CROSS-SYSTEM-GRAPHIC-FORMS-RESEARCH-AND-DESIGN-R1.md)，不改变既有研究NEXT和软件门禁。

研究 NEXT 按证据推进，治理见[四项目约定及当前行动](CROSS-PROJECT-CONTEXT-GOVERNANCE-R3.md)末节。四仓独立验收。模型变化、文件变小或 CI 成功均不能证明平台问题已解决。

1. 同一对话的“继续”先仅核远端 HEAD；若未变且该 HEAD 的 CI 已验收、既有回执仍可用，复用已核材料，不重读入口或日志。新对话或 HEAD/CI/依赖变化按下列完整规则恢复。首调用直接用已知 GitHub 工具或仅精确匹配所需名称。在工具内解析，禁止回显目录、原日志、整树、状态或历史长串，禁止枚举字符串索引。所有主动输出经同一限幅出口，先按类型和字段白名单投影，序列化超过 3000 字符只报长度并按需分页。启动累计目标 6000 字符。必要原证据另行定向展开，不静默截断。
2. 远端 main 唯一权威。现场定位完整 HEAD、tree、最近提交、开放 PR、该提交全部适用 Actions。固定该 SHA 读取 foundation-records 的 R2、R3 两行 JSON，在工具层核验。WORK 可用 `python -m scripts.context_resume --head <SHA> --job-log <该任务日志>`，或用 `--receipts <R2文件> <R3文件>`。日志只在工具内处理，省略回执时仅本地复算。查验缺失、失败或分支变化须回到同一提交的权威文件复核，不借用旧 CI，不推进未验收的依赖。
3. 同一树核对全部绑定、章程和实际依赖、工作路径、OPEN 身份和 P0、共同研习和独立复读前沿。校验完整 NEXT 长度及摘要、首行和历史尾部。首行只导航。历史义务用 `python -m scripts.context_next_r3 --head <SHA> --contains <词>` 定位，再按行和偏移取原文。未匹配不能判闭。研习位置按[归档契约](CONTEXT-ARCHIVE-R3-PILOT.md)核原档并只追加 append_suffix。NEXT 新行动按整行前置，保留原串。
4. 依赖 blob 变化或有疑义时补读[完整 R1](PROJECT-CONTINUITY-PROTOCOL-R1-FULL-20261214.md)、[R2](PROJECT-CONTINUITY-PROTOCOL-R2.md)对应原文。所有学术、来源、隐私、权限、出版、复读、条件反例、跨术数、第三书和软件冻结门禁继续生效。实质边界及时提交、读回和验收，不把 HEAD 写入状态，治理不计研究单元。默认回执 review 列出复审提示。真实新对话只记一次，按 R3 末节核实后追加，不能用自动测试代替。未知保持未知。
位置开头的占位符不代表历史为空。需查 0212 及以前时按归档契约末节取回原对象，旧页码与旧 NEXT 仅供考证。
来源登记已改为唯一manifest＋不可变快照及增量；按[迁移契约](continuity/SOURCE-REGISTRY-MIGRATION-DEPENDENCY-AUDIT-R1.md)固定HEAD回放，禁止整本重写或直接把manifest当记录表。优先有界查询；CI核分片/增量及历史链。
<!-- DALIUREN-RESUME-ENTRY-END -->
