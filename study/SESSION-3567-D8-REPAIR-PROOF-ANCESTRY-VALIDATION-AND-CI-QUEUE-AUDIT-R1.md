# SESSION-3567｜末端链修复证明的历史祖先绑定与CI队列审计 R1

2027-01-02 · D8 · 承 SESSION-3566。目标：复核修复证明是否能在GitHub Actions使用相邻提交作为base时仍追溯最初损坏提交；补齐证明的历史提交绑定和端到端测试。

## 一、发现的验收缺口

GitHub Actions的历史转换步骤对每次push使用事件的before/after两个相邻提交。修复manifest的提交早于proof-gated验证代码；因此后续代码提交的before提交已经含修复后的manifest。若修复验证器只要求before提交本身就是损坏manifest，就无法在正常相邻提交流程中核验历史修复。

此缺口不会使当前manifest回放失败，但会使历史修复证明未被真正消费，不能把普通UNCHANGED端点通过误认为修复过程验收通过。

## 二、修订后的历史证明模型

proof文件新增精确broken_head：
- anchor_head：最后一个有效前缀提交；
- introduced_by：首次引入错误第267项链头的提交1b362ebf7b86b817d483562d544855b27e52ae49；
- downstream_append_by：追加错误第268项的提交df62a892268e3aebfc0b1071cedb38368964fa09；
- broken_head：具有268项delta及损坏chain_tip的精确提交df62a892268e3aebfc0b1071cedb38368964fa09。

验证器现要求：
1. 所有证明提交均为40位SHA并处于正确祖先顺序：anchor → introduced_by → downstream_append_by → broken_head → 相邻base → 新HEAD。
2. introduced_by提交的manifest必须恰有267项delta，chain_tip与错误第268项的previous_chain相符。
3. downstream_append_by提交的manifest必须恰有268项delta，chain_tip等于记录的损坏链头。
4. broken_head的manifest Git Blob必须与证明中记录的损坏manifest Blob精确一致。
5. 新HEAD的快照、前267项delta引用、旧/新末端对象内容（除previous_chain外）及新链头均按证明逐项复算。
6. 当前相邻base即使已经是修复后manifest，也必须验证其祖先中的broken_head；结果将以historical_repair字段嵌入普通端点转换回执。

## 三、端到端测试增强

更新tests/test_registry_transition.py的测试夹具：
- 建立有效锚点；
- 建立引入前一合法delta的introduced提交；
- 建立损坏末端delta及broken提交；
- 建立修复后manifest和proof提交；
- 再建立一个后续相邻提交；
- 对“相邻base已修复”的情况调用transition，要求既通过UNCHANGED端点检查，又返回REPAIRED_TERMINAL_DELTA_CHAIN历史证明结果。

因此测试覆盖了实际CI相邻提交场景，而不仅仅覆盖旧HEAD直接等于损坏HEAD的简化情况。

## 四、最新保存与CI状态

- proof更新提交：ebdc5006c5d071b8c7873debba83b2418ff39845。
- 历史祖先绑定验证代码：c2b7935c1c763098be49d19ee59f725491ccc0dc。
- 证明测试补充：cdb97fc011b25893b40cec10c3ffdf78073b503c、b9c9a250c5e10ea8e4785b7be089f73ebb3bf05d。
- 对introduced_by/downstream_append_by真实manifest状态的二次约束：28879ffb6d96bf7afcd8ee02699f107f4e219abb。
- 测试夹具对应真实祖先提交链：ac60eb0b13c57420b18e331e18fe48e746a08064。
- 当前HEAD：ac60eb0b13c57420b18e331e18fe48e746a08064。
- 当前Actions run：53288591722；foundation-records、Windows、Windows runtime parity、Linux窗口、Windows打包五个job均为queued，尚未开始运行。

尚无本轮CI执行结果。此前run 53287508045、53288010122等也曾处于排队状态；本轮只读取状态，没有重复提交空变更或宣称runner故障根因已确认。

## 五、下一步

1. 等待run 53288591722实际分配runner；优先读取foundation-records具体步骤。
2. 若失败，按日志修复测试/校验逻辑；不得改变来源条目或放宽链校验。
3. 若通过，核对历史转换回执中确实包含historical_repair及正确broken_head、proof blob和前缀数量。
4. 再检查Python/Node独立回放、R2/R3固定HEAD回执、其余研究审计及桌面/排盘测试。
5. 完整Actions全部通过后，才将SESSION-3566标记验收完成，并恢复《口鉴撮要歌》前十页结构细化与文献实体对照。

正式last_completed_work_unit仍为SESSION-2523、正式NEXT SESSION-2524、189 OPEN/P0=1、第三书门禁及生产排盘软件冻结均不变。本SESSION只完善历史修复证明，不引入术理结论或生产算法变化。


## 六、端到端测试夹具的前驱链一致性修正

本轮进一步检查测试夹具，发现模拟 introduced_by 提交时，manifest.chain_tip 仍是合法 penultimate_tip，而损坏末端delta的previous_chain被设为全f值。这样测试无法满足生产证明中的约束“introduced_by manifest.chain_tip == old_terminal_previous_chain”，即使生产证明字段和代码正确，夹具仍会失败。

已修正 tests/test_registry_transition.py：
- 先生成有效的前缀delta，保留其独立重算值 penultimate_tip；
- 将introduced提交的manifest chain_tip明确设为故障链头（测试用全f值），模拟第267次写入错误；
- downstream/broken提交追加previous_chain指向该故障链头的末端delta；
- 修复后的末端delta previous_chain回指penultimate_tip；
- 保持相邻base已修复场景及历史证明检查。

最新测试代码Blob：15215d0e149248cc314aa0f63d1facd62465255a。
对应Actions run 53288918527仍为queued，五个job均未分配runner；尚未取得测试执行结果。

## 七、当前验收边界与下一工作包

本轮完成的是静态逻辑审查和测试夹具一致性修正，不等于实际执行测试。proof-gated repair尚未获得CI验收。

下一工作包 SESSION-3568：
1. 等待run 53288918527的runner；若仍queued，记录平台排队状态，不制造无意义提交。
2. runner启动后，首先检查foundation-records的Validate foundation、registry consumer audit、双运行时回放、R2/R3回执、R3历史转换和新增端到端测试。
3. 特别确认历史转换回执含historical_repair，并绑定broken_head=df62a892268e3aebfc0b1071cedb38368964fa09、introduced_by=1b362ebf7b86b817d483562d544855b27e52ae49、downstream_append_by=df62a892268e3aebfc0b1071cedb38368964fa09。
4. 全部基础步骤通过后再验收其他桌面与排盘测试。任何失败均按日志修复，不更改历史来源行、不放宽链校验。
5. 完整Actions成功后恢复《口鉴撮要歌》前十页结构细化与文献实体对照。

正式历史last_completed_work_unit仍为SESSION-2523，正式NEXT SESSION-2524、189 OPEN/P0=1、第三书门禁及生产排盘软件冻结不变。
