# 大六壬项目连续性协议 R1 — 紧凑入口 R2.5（2026-12-14）
用户启动语不变。远端 main 是唯一进度事实源。旧完整 R1 原字节保存在 [完整约束与历史](PROJECT-CONTINUITY-PROTOCOL-R1-FULL-20261214.md)，R2 详规在 [上下文治理](PROJECT-CONTINUITY-PROTOCOL-R2.md)。本入口仅替代启动取数方式；全部学术、质量、隐私、软件冻结、出版、复读及证据约束仍生效。不得删除旧约束或历史待办。
**故障优先**：用户报告新对话首轮即截断；此前 R2.4 仍出现整篇协议和工具目录回显。本次将常用入口物理缩短，不称平台故障已修复。
1. 首调用只精确匹配 GitHub fetch_file/fetch（已知名称直接调用），每次工具输出统一限幅：`const emit=v=>{const z=JSON.stringify(v);text(z.length<=3000?z:JSON.stringify({error:"OUTPUT_BUDGET_EXCEEDED",length:z.length}))};` 禁止其他 text、原始响应、全工具目录、原日志、完整大 JSON/tree；字符串只测长度或截取，不枚举索引。启动主动输出目标≤6000字符，非平台上限。
2. 从远端获取 main 的实时 HEAD/tree、最近提交、开放 PR、精确 HEAD Actions；在工具层解析并投影必要标量、状态及变更。所有文件固定该 HEAD；不得将其他提交的 CI 当当前验收。读取同一 HEAD 的现有精确恢复回执（verify-foundation.yml 中 Emit exact-head bounded recovery receipt），工具层验证、投影，不回显完整日志。WORK 可运行 scripts/verify_project_state.py --resume-head <完整SHA>。
3. 在工具层解析权威 docs/PROJECT-CURRENT-STATE-R1.json、tree、OPEN 台账，核对所有工作路径及开放问题身份、P0；保留完整 NEXT，按原 R2 的全文/尾部摘要、长度及首行验证回执。只返回版本、当前 SESSION 路径、当前行动、P0、共同研习/独立复读前沿的必要字段。仅以活动首行作导航，不将它冒充全部 NEXT；相关历史义务按主题分页取出。无回执或验证失败，按完整R1/R2对同一blob有界核查，不假称恢复通过。
4. 章程、路线图、架构、数字来源、共同研习方法、长期愿景、来源及问题台账等按绑定blob变化与实际依赖核验，必要原文、P0、条件、反例、跨术数关联不得省略。历史会话、完整R1及R2只在需要时按行取；完整约束持续有效，不重复注入全文。启动有异常先保存事实、修复入口，不推进依赖未验收的研究。
5. 在实质成果边界按原规范提交、读回、验收，保持状态与NEXT一致。研究单元按真实独立增量，不计治理文字；未通过门禁不宣称完成。不得将当前HEAD写进权威状态。用户报告的触发频率与已知工具输出异常单列；观察至少三个可比新对话，未知平台内部原因保持未知。
固定启动语：继续《大六壬》项目：chinaneedM/daliuren-research，main。按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 的远端最新规范恢复并继续推进。
2026-12-14 用户明确：两项专项（上下文治理、长期方法演进）最高优先；实质研究/功能复原暂缓，保持各自NEXT，待用户确认恢复。按 [R3 总体设计与迁移计划](CROSS-PROJECT-CONTEXT-GOVERNANCE-R3.md) 的当前治理 NEXT 定向推进；不移动实质研究断点。其他项目独立适配。
R3存储兼容：current_study_location 已改为归档引用对象；固定HEAD验原档及追加后缀，不全量回显。正常追加只改 append_suffix（保留分隔符），禁止覆盖对象或删历史；读写、回滚按[试点契约](CONTEXT-ARCHIVE-R3-PILOT.md)执行。活动义务未自动分类。
R3紧凑回执仅展示：工具层比对完整R2、绑定、NEXT及归档摘要后使用；不以关键词命中判定历史义务完成。
<!-- DALIUREN-RESUME-ENTRY-END -->
