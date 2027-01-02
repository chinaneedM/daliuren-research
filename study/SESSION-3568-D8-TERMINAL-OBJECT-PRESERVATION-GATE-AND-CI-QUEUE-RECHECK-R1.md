# SESSION-3568｜末端原对象保留门禁与CI队列复核 R1

2027-01-02 · D8 · 承 SESSION-3567。目标：继续审查proof-gated终端修复的对象保留边界，并检查GitHub Actions是否已开始执行。

## 一、对象保留语义补强

终端修复采用内容寻址对象，不覆盖原错误对象，而是增加修正previous_chain后的新对象。此前修复证明已比较新旧对象除previous_chain外的全部字段，但验证器尚未在新HEAD上再次确认旧对象路径仍然存在且内容不变。

已在scripts/registry_transition.py补强：
- 在损坏HEAD读取旧末端对象；
- 在修复后的新HEAD再次读取旧对象的原内容寻址路径；
- 要求新HEAD中的旧对象解析内容与损坏HEAD逐字段相同；
- 不存在、被替换或改变时拒绝修复；
- 回执增加original_terminal_preserved=true及原对象摘要。

tests/test_registry_transition.py同步增加断言，要求历史修复回执确认旧对象仍被保留，且摘要等于原错误末端delta。

这使“保留历史原件”从说明文字提升为可执行门禁。修正仅涉及验证器和测试，不改manifest、快照、来源行、见证行或旧/新delta对象。

## 二、静态路径复核

重新核对proof-gated路径：
1. 精确读取proof对象及Git Blob SHA；
2. 验证anchor → introduced_by → downstream_append_by → broken_head → 相邻base → new HEAD祖先顺序；
3. 核对introduced_by manifest为267项delta及错误前驱链头；
4. 核对downstream_append_by manifest为268项delta及损坏链头；
5. 核对broken_head manifest Blob；
6. 复算第267项正确链头；
7. 核对旧末端对象保留、新末端对象仅修改previous_chain；
8. 由完整load_pinned验证新HEAD全部268项delta链；
9. 在相邻base已修复场景中输出historical_repair回执。

静态审查通过不等于运行时测试通过；仍需Actions执行结果。

## 三、GitHub Actions队列

本轮最新验证提交为685d06f26d416dffeec26ca7fe32acacbe7b72b2，Actions run 53289307867。检查时五个作业仍均为queued，未分配runner。

随后测试断言提交9b0c32babb8ec86f5568e534f8c4ba883ba3c720尚未取得运行结果。当前尚无证据确认：
- 新增端到端测试通过；
- 工作树和固定提交回放通过；
- 历史转换回执包含historical_repair；
- 完整Actions通过。

不将排队误报为测试失败，也不将排队误报为通过。本轮未重复触发无效提交来试图强制runner调度。

## 四、下一工作包 SESSION-3569

1. 核对最新HEAD和Actions运行记录，确定9b0c32b之后是否有实际push run。
2. 若runner已启动，优先检查foundation-records失败步骤及日志；若仍queued，记录状态并避免空提交。
3. 若测试失败，按具体失败修正验证器或夹具，保留旧对象和链规则。
4. 若基础门禁通过，核对Python/Node独立回放、R2/R3回执、历史转换证明、档案/位置索引及确定性排盘测试。
5. 完整Actions通过后，结束来源台账治理阻断，恢复《口鉴撮要歌》前十页结构细化及《口鉴撮要歌》《口鉴奥旨》《六壬口鉴》篇章级对照。

正式历史last_completed_work_unit仍为SESSION-2523；正式NEXT SESSION-2524；189 OPEN/P0=1；第三书、案例预注册、共同研习/独立复读和生产排盘软件冻结门禁不变。
