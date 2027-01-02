# SESSION-3573｜来源台账全尾段审计与多增量修复 R2 候选

2027-01-02 · D8 · 承 SESSION-3572。目标：基于真实Windows Runtime Parity失败，扩大审计范围，确认268项delta完整链路，并对第252–268项尾段建立可复算的内容寻址修复。

## 一、发现：故障不止末端一项

历史Windows Runtime Parity run 53288460404 的测试test_source_registry_recent_delta_chain报告：第267项前一delta文件实际SHA-256与manifest路径摘要不一致。核对GitHub精确Git Blob后，确认该对象在Git仓库中的实际内容SHA-256为26feb61bbb1443e81897c6391a3aab7707dbf46c18bb924d4a7079768c3edfbf，而manifest引用为3843292d8a06803905a30ecaf7d7e026b28ebbafe6c8dcb1f54a7488e4bf3ce3；文件长度相同，Git Blob SHA1与GitHub返回blob ID相符，排除工具摘要截断。

随后按每15项一批独立读取全部268项对象，逐项核对字节长度、SHA-256内容地址和previous_chain。第1–251项全部通过；首个连续链断点位于第252项。第252–268项存在多次previous_chain分叉，且第255、261、262、263、265、266、267项内容地址摘要与实际对象字节不一致。原末端修复R1只处理了第268项，未覆盖这段尾部历史，不能作为完整修复。

## 二、审计结论与安全边界

- 有效未变前缀：第1–251项，重新计算的前缀chain_tip为87abf011a981bb9c4cbe6f1ccfdd98c26d8b30b1f338df372927fabf1911fa4b。
- 需重建尾段：第252–268项，共17项。
- 17项原对象均保留，不覆盖、不删除；修复后manifest将改指向17个新内容寻址对象。
- 对每个新delta仅修改previous_chain字段，其余entries、external_witnesses、corrections及元数据字段与原对象解析结果保持相同。
- 新尾段逐项重新计算previous_chain、对象SHA-256及字节长度；最终chain_tip=297c76b7cf36c55975e3a2ecf8486048bab60d6c632ff408c9c46b04f4f35c12。
- 原快照和前251项delta引用保持不变。原旧尾段对象及R1修复记录继续留存。

## 三、R2修复证明与验证器

新增proof文件docs/source-registry/repairs/tail-chain-repair-002.json，固定修复前HEAD及manifest Blob、原始损坏提交、未变前缀数量251及其chain_tip、17项old_tail和17项new_tail引用、新最终chain_tip。

新增_tail_repair验证器：
1. 检查old_head、broken_head和新HEAD祖先关系；
2. 验证旧manifest Blob精确匹配；
3. 验证快照及前251项delta引用不变；
4. 对前缀重新回放并复算prefix_chain_tip；
5. 在新HEAD中验证17项旧对象仍与旧HEAD的Git Blob/字节完全一致；
6. 验证17项新对象内容摘要、长度、previous_chain及最终chain_tip；
7. 对比新旧每一项delta，要求除previous_chain外所有载荷字段完全相同；
8. 新HEAD仍须通过完整load_pinned，不跳过任何校验。

load_workspace_verified和registry_transition.transition已接入R2尾段证明路径，保留R1单末端路径以供历史测试/记录审计。

新增端到端测试，构造错误对象路径与分叉尾段，验证多delta尾段修复在相邻提交场景下的历史回执及旧对象保留。

## 四、未变事项

本轮没有更改任何来源条目的语义内容，没有改动snapshot，没有删除旧对象；只为第252–268项建立新的previous_chain版本与内容寻址引用。正式历史OPEN 189/P0 1保持不变。生产排盘算法继续冻结。

## 五、下一步 SESSION-3574

等待最新Actions执行并检查：Validate foundation、268项完整来源台账回放、多delta尾段修复端到端测试、registry consumer audit、Python/Node双运行时、R2/R3回执及历史转换回执、Tanyuan独立研究复算、确定性排盘测试/基准及桌面测试。

如果验证器拒绝修复，读取首个精确错误并修正证明/代码，不改变原对象与来源记录。全部通过后再结束来源台账治理阶段，恢复《口鉴撮要歌》前十页结构细化和三种口鉴文本篇章级对照。
