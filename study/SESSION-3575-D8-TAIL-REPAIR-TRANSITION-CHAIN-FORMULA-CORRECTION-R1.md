# SESSION-3575｜多增量尾段历史转换链哈希公式修正 R1

2027-01-02 · D8 · 承SESSION-3574。目标：读取最新Actions结果，分离已通过门禁与剩余失败，修正R3历史转换中的尾段前缀链重算。

## 一、run 53299113766实际结果

通过：Validate foundation；registry consumer inventory audit；Python/Node兼容来源台账双运行时完整回放；R2精确HEAD bounded recovery receipts；R3独立恢复审计（result=PASS，bindings=316、work_paths=3406、OPEN=189、P0=1）；Windows desktop；Linux desktop window；Windows package。

未通过：R3 history transition。Windows Runtime Parity在本次读取时仍处于执行中，尚未取得最终结论。

## 二、R3失败的精确根因

日志显示registry_transition._tail_repair在复算前251项时抛出ValueError('unchanged prefix object or chain invalid')。

静态对照registry_compat.py正式链公式与registry_transition.py：正式公式输入为ASCII前缀DLR-REGISTRY-R2、LF字节、previous tip、LF字节、delta SHA-256、LF字节；_tail_repair两处新公式却因代码生成时转义多一层，实际Python字符串包含字面反斜杠+n，而非LF换行字节。

因此不是前251项对象或manifest再次损坏，而是新增验证器复算时使用了错误的哈希输入字节。Python/Node完整回放已通过，证明正式来源链有效；错误仅位于R3过渡证明辅助函数的独立重算公式。

## 三、修正

已将scripts/registry_transition.py中两处_tail_repair哈希公式恢复为与registry_compat.py完全相同的LF字节协议：前缀每项tip更新及新尾段每项tip更新。同步将tests/test_registry_transition.py中的multi-tail模拟夹具哈希公式改为同一LF协议，确保测试模拟生产协议。

没有修改SOURCE-REGISTRY manifest、268项对象引用、251项前缀对象、17项新尾段对象、17项旧尾段对象、tail-chain-repair-002.json或生产排盘算法。

## 四、当前待验收

本轮公式修正尚无新Actions结果。下一轮必须确认R3 history transition输出REPAIRED_DELTA_TAIL；preserved_prefix_deltas=251；repaired_tail_deltas=17；original_tail_objects_preserved=true；new_chain_tip与manifest chain_tip及proof new_chain_tip完全一致。之后检查R3 archive/location、typed location、Tanyuan replay、deterministic chart tests/benchmark和Windows runtime parity。

## 五、研究门禁与不变量

正式历史last_completed_work_unit仍SESSION-2523；正式NEXT SESSION-2524；189 OPEN/P0=1。第三书、案例预注册、共同研习/独立复读和生产排盘软件冻结不变。

## 六、下一工作包 SESSION-3576

检查修正后的R3历史转换及其后续foundation步骤；再读取Windows Runtime Parity最终状态。若失败按精确日志处理，不更改来源内容，不放宽内容地址或previous_chain规则。所有Actions门禁通过后恢复《口鉴撮要歌》前十页结构细化与《口鉴奥旨》《六壬口鉴》篇章对照。
