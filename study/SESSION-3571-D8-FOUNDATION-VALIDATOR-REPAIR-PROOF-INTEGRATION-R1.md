# SESSION-3571｜基础验证入口接入proof-gated修复回放 R1

2027-01-02 · D8 · 承 SESSION-3570。目标：根据真实Actions日志定位终端修复未被基础验证入口消费的原因，并使工作树验证仅在完整历史证明成立时接受修复后的来源台账。

## 一、实际失败根因

读取Actions run 53287246114、53287271675、53287508045、53288010122的foundation-records日志，均显示在：
- scripts/verify_project_state.py 第82行；
- 调用 registry_compat.load_workspace(ROOT)；
- registry_compat.load() 第152行；
- 抛出 ValueError('delta chain')。

此前虽然已建立proof-gated逻辑于scripts/registry_transition.py，并在工作流后续步骤调用双运行时/历史转换，但工作流的第一步“Validate foundation”先直接调用严格load_workspace，因而在进入proof-gated步骤之前就终止。故先前修复链头的manifest仍然是正确的，但proof验证逻辑没有接入最早的工作树验证入口。

这解释了为什么后续Actions仍报同一个delta chain：不是新manifest仍有错，而是第一道基础验证没有识别经过证明的历史修复。

## 二、修复实现

新增scripts.registry_transition.load_workspace_verified(root)：
1. 首先按原有严格方式调用registry_compat.load_workspace。
2. 只有错误精确为ValueError('delta chain')时，才进入修复证明分支；其他错误原样抛出。
3. 通过Git精确HEAD读取proof文件及当前manifest/对象。
4. 对当前HEAD执行完整load_pinned，要求所有268个delta的对象摘要、长度、previous_chain和最终chain_tip均通过。
5. 从proof取得精确broken_head，并调用proof-gated终端修复验证器，核对anchor、introduced_by、downstream_append_by、broken_head祖先顺序，旧manifest Blob、前267项引用、旧对象保留、新旧对象单字段差异及新链头复算。
6. 只有以上全部成立才返回当前逻辑registry；没有修改工作树文件、没有跳过任何delta，也没有放宽registry_compat.load的普通校验规则。

verify_project_state.py改为调用load_workspace_verified；其余固定HEAD位置索引检查仍保留原有load_pinned流程。

## 三、测试补充

tests/test_registry_transition.py的proof-gated Git fixture增加load_workspace_verified(self.root)调用，并断言修复后逻辑registry中的external_witnesses数量正确。此测试覆盖第一道基础验证入口，不再只测试后续历史转换函数。

同时确保helper在模块导入与脚本直接执行两种模式下均能正确导入registry_compat。

## 四、CI队列状态

最新HEAD b5f79f506a30b74c4d832ce2c6017777b9e94c26触发Actions run 53290481539。检查时五个作业仍queued。最近50次push运行中，旧队列仍有16 queued、1 in_progress、28 completed/failure、5 completed/cancelled。最新run仍为唯一最新同分支验证目标；旧的无并发配置运行可能继续占用Runner。

因此本轮只完成根因修复与保存，尚无运行时通过结果。不能宣称foundation或完整Actions已通过。

## 五、未改变的边界

- docs/SOURCE-REGISTRY-R1.json、268项delta manifest、原始snapshot、旧末端对象、新修正对象、proof内容均未改。
- OPEN问题189/P0=1不变。
- 正式历史last_completed_work_unit仍SESSION-2523，正式NEXT SESSION-2524。
- 生产排盘算法继续冻结；本轮不涉及术理算法与研究结论。

## 六、下一工作包 SESSION-3572

检查最新HEAD Actions run，优先验收：
1. Validate foundation是否通过proof-verified workspace loader；
2. proof-gated terminal repair端到端测试；
3. registry consumer audit；
4. Python/Node双运行时完整回放；
5. R2/R3回执及R3历史转换回执（必须包含historical_repair及原对象保留证明）；
6. R3 archive/location index、Tanyuan独立复算；
7. 确定性排盘单测、性能基准及Windows/Linux桌面测试。

若失败，读取精确日志，按根因修复，不改来源条目、不放宽previous_chain。全部通过后恢复《口鉴撮要歌》前十页结构细化与三种口鉴文本的篇章级对照。
