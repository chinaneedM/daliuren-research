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
