# 大六壬｜固定续接入口 R3（2026-12-25）

继续《大六壬》项目：chinaneedM/daliuren-research，main。按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 的远端最新规范恢复并继续推进。

<!-- DALIUREN-ACTION -->
普通“继续”按 PROJECT-WORK-PACKAGE-EXECUTION-R1.md 执行完整工作包；先核状态 execution_policy.research_navigation 与原 NEXT。取证、反例、验证、修复、保存和验收在同轮连续推进；15分钟仅可作内部检查点，数量、提交、CI或记录写完不自动收尾。到交付验收、用户叫停、必要外部输入缺失或真实执行限制才结束。软件冻结和学术门禁不变。
<!-- DALIUREN-ACTION-END -->

## 当前执行规则

以[完整工作包执行 R1](PROJECT-WORK-PACKAGE-EXECUTION-R1.md)为当前执行节奏；R2、R3及历史全文中的旧单元配额、强制分段计时与专项暂停安排不再作为当前结束条件。治理随实际任务观测，研究与软件边界不变。跨术数图式按[图式研究原则 R1](CROSS-SYSTEM-GRAPHIC-FORMS-RESEARCH-AND-DESIGN-R1.md)。

1. 同对话“继续”先核远端 HEAD；未变、该 HEAD 已验收且材料仍可用时复用，不重复展开入口、树或日志。新对话及 HEAD/CI/依赖变化才完整恢复。工具仅取所需声明；先解析再按字段投影，单次输出目标3000字符、启动目标6000字符，超出时报告范围并按需分页。不得对字符串枚举索引，必要原证据不静默截断。
2. main 唯一权威。定位完整 HEAD、tree、相关提交/PR及全部适用 Actions；固定同一 SHA 核 foundation-records 的 R2/R3 回执。WORK 可用 `python -m scripts.context_resume --head <SHA> --job-log <日志>`，或 `--receipts <R2文件> <R3文件>`。缺失/失败/变化时回到同提交权威文件；旧CI不能验收新依赖。
3. 同树核绑定、章程、路径、OPEN/P0及共同研习/独立复读前沿。当前状态的 execution_policy.research_navigation 标明 SESSION-2701 与历史状态 SESSION-2523 的差异，只导航真实已存研究，不推定中间义务关闭。完整 NEXT 长度和摘要仍核；历史义务用 `python -m scripts.context_next_r3 --head <SHA> --contains <词>` 定向取原文。原串保留，新行动仅按整行前置。
4. 研习位置按[归档契约](CONTEXT-ARCHIVE-R3-PILOT.md)核原档并只追加 append_suffix。0212以前按契约取回原对象，占位符不代表历史为空。来源登记按[迁移契约](continuity/SOURCE-REGISTRY-MIGRATION-DEPENDENCY-AUDIT-R1.md)回放唯一manifest、快照与增量；有界查询，不整本重写、不把manifest当记录表。
5. 学术、来源、隐私、权限、出版、复读、条件反例、跨术数、第三书与软件冻结门禁见[历史全文](PROJECT-CONTINUITY-PROTOCOL-R1-FULL-20261214.md)及[R2](PROJECT-CONTINUITY-PROTOCOL-R2.md)，依赖变化或疑义才定向复读。[四项目治理 R3](CROSS-PROJECT-CONTEXT-GOVERNANCE-R3.md)保留观测与复审。实质边界保存、读回和验收后继续工作包；不把 HEAD 写入状态，不把治理算研究成果。真实新对话仅计一次，未知保持未知。
<!-- DALIUREN-RESUME-ENTRY-END -->
