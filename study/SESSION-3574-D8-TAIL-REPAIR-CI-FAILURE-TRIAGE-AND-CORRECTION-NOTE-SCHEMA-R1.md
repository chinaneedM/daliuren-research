# SESSION-3574｜多增量尾段修复CI失败分诊与非变更型校正记录模式 R1

2027-01-02 · D8 · 承SESSION-3573。目标：读取真实Actions日志，修正尾段重建后暴露的来源登记兼容性问题与端到端测试夹具错误。

## 一、最新CI实际结果

Actions run 53294170851已完成，未通过：desktop-windows、desktop-linux-window、desktop-windows-package成功；desktop-windows-runtime-parity和foundation-records失败。

Foundation首个错误发生在registry_compat.py的apply()，对delta.corrections中两条记录执行旧式字段检查table/id/before/after/reason/evidence，抛出ValueError('unexpected fields')。第266项和第268项delta各含一条结构化学术解释校正记录，字段为id、target_source、field、previous_interpretation、revised_interpretation、basis。其用途是记录对既有文献解释的审慎修订，不修改entries中的来源行，也不删除旧解释。此前registry_compat遗漏了该已实际使用的校正记录模式。

Windows Runtime Parity同样在该字段检查处失败。新multi-tail端到端夹具的ls-tree -z正则把TAB/NUL转义写成双反斜杠，导致正则未匹配Git实际输出；这是测试夹具错误。

## 二、registry_compat校正记录模式补充

新增严格的非变更型学术解释校正分支：精确字段集id、target_source、field、previous_interpretation、revised_interpretation、basis；校正ID符合DLR-COR-NNNN-NN；target_source必须指向当前登记source；解释字段为非空字符串；basis为非空字符串列表且至少含一个当前已登记external_witness ID。该记录只作审计说明，不修改source或witness行。其他形状仍走原有before/after校正分支，不放宽普通变更校验。

## 三、测试夹具修正

修正multi-tail测试的git ls-tree -z正则，改为匹配实际TAB和NUL分隔。新增test_non_mutating_scholarly_correction_note，验证有效解释校正记录可被接受但source/witness数据不变；缺少已登记见证依据时必须拒绝。保留multi-tail测试，覆盖前缀、模拟尾段、旧对象保留及相邻HEAD历史回执。

## 四、来源数据状态

本轮没有更改SOURCE-REGISTRY manifest或17项新尾段对象；没有覆盖/删除任何旧对象。完整尾段复算仍为268项，chain_tip仍为297c76b7cf36c55975e3a2ecf8486048bab60d6c632ff408c9c46b04f4f35c12。R2尾段修复验证器及证明保持不变。生产排盘算法继续冻结。

## 五、待验收

本轮修正尚未获得新的Actions执行结果。下一轮必须确认Validate foundation、multi-delta-tail repair测试、非变更型解释校正记录测试、Python/Node双运行时、R2/R3回执和历史转换、排盘及桌面测试全部通过。

## 六、下一工作包 SESSION-3575

检查新Actions的foundation-records和windows-runtime-parity日志。若失败，按首个真实错误修正，不放宽SHA-256、previous_chain、来源字段或旧对象保留门禁。基础门禁通过后继续验收排盘及桌面测试；完整通过后恢复《口鉴撮要歌》文本谱系研究。

正式历史last_completed_work_unit仍为SESSION-2523；正式NEXT SESSION-2524；189 OPEN/P0=1；第三书门禁、案例预注册、共同研习/独立复读和生产排盘软件冻结不变。


## 七、同批见证注册顺序的补充修正

最新Actions run 53298460146显示，前述非变更型解释校正分支已识别正确，但在第266项delta上仍拒绝basis：其见证DLR-WIT-8180与校正记录同处一个delta。apply()先遍历corrections，再把该delta的external_witnesses追加到累计registry，因此只查询此前累计见证会产生错误拒绝。

已修正basis校验：可用见证集合为“此前已登记见证 + 当前delta同时追加的external_witnesses ID”；校正记录仍必须至少引用其中一个真实见证ID。delta结束时原有row()/validate()继续验证新见证行结构及来源关联。测试同步改为校正basis引用同一delta新增的new-witness，并保留缺少见证ID时必须拒绝的反例。

该修正只调整同一原子delta内部的校验时序，不改变delta内容、来源数据或校正的非变更语义。


## 八、同批新增来源与见证的引用顺序

最新run 53298657339的精确错误进一步显示，DLR-COR校正记录的target_source也可能与basis见证一样，在同一delta中首次登记。apply()在corrections阶段执行时，累计registry尚未追加该delta的entries。因此target_source验证现调整为“此前累计source ID + 当前delta entries中的source ID”；basis验证为“此前累计witness ID + 当前delta external_witnesses中的witness ID”。同一delta末尾仍执行原有row与validate完整结构校验。测试现以同一delta新增source和witness作为校正目标与证据，另保留无witness basis的拒绝反例。


## 九、Node独立回放器的镜像校验补齐

run 53298872548的Validate foundation与registry consumer audit均通过，但双运行时步骤在Node scripts/registry_pinned_replay.mjs失败。日志显示Node仍将所有非旧特例corrections解释为before/after行变更，未实现Python端刚增加的非变更型学术解释校正记录模式。已在Node apply()增加同一精确字段集分支：校正目标source可来自累计registry或当前delta entries；basis见证可来自累计registry或当前delta external_witnesses；要求至少命中一个见证ID；解释字段和basis均作严格非空检查；记录不修改source行。普通before/after校正路径保持原样。下一次Actions必须证明Python/Node对全部268项增量的结果完全一致。
