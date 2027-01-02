# SESSION-3566｜来源台账末端增量链修复候选、显式证明与验收状态 R1

2027-01-02 · D8 · 承 SESSION-3565。目标：在保留历史原件的前提下修复第268个末端增量的previous_chain，并让历史转换门禁仅接受一项有明确证据、可独立复算的终端字段修复。

## 一、根因定位收束

固定提交序列核查：
- f451e851461b40a433f2e921fbddf3885f81f94d：266个delta，chain_tip=c7648729...，为最后一个已确认可回放的R2锚点。
- 1b362ebf7b86b817d483562d544855b27e52ae49：首次把第267个delta引用加入manifest，并把chain_tip改为61f06d...；按协议公式应为78f87a...。该提交的foundation-records在verify_project_state阶段已失败。
- 957a02d24bff2f1d3aeb2c7d11ced0fe4e31700d：把临时delta对象按内容摘要落位；临时与正式对象Git Blob SHA相同、字节完全一致。
- 836a4837c47a0bd8fe00e9f2e1035a4f8c3dc318：删除临时路径，不改变正式对象内容。
- df62a892268e3aebfc0b1071cedb38368964fa09：追加第268个delta，其previous_chain沿用错误61f06d...，manifest链头再写为244632...。

Git历史中未发现第267次写入时有任何chain生成器代码改动；提交1b362仅修改manifest引用与chain_tip。因此可以确认错误属于当时manifest写入结果，但不能在没有执行日志的情况下进一步断言是人工笔误、并发覆盖或具体计算器错误。此原因保持UNKNOWN，不猜测。

## 二、独立复算与修复内容

- 第267个delta引用：3843292d8a06803905a30ecaf7d7e026b28ebbafe6c8dcb1f54a7488e4bf3ce3。
- 以锚点chain_tip=c764...计算第267项后，精确值为78f87a3912e593b1928932422147a891505ad531bc8aa8b56196fb70c8389f92。
- 原第268个delta 226d0f1fa1535e3d8b5974047352c2ee596cc1b4ddb3ebf6d0a376965f46f174，其previous_chain=61f06d...；按旧previous_chain和旧对象SHA复算的末端值为61b86eab2c1655cf2445336484c061ec7715b20c2008fdae9fad684a95506deb，与旧manifest的244632...也不一致。
- 仅修改第268个delta的previous_chain为78f87a...，其余JSON字段、entries、external_witnesses、corrections全部保持相同；新对象SHA256=386b01616381bd6ecbaeaba310719b7e4d107f571b838e782dd742a401d922e6，6931字节。
- 以新previous_chain及新对象SHA复算chain_tip=78175fd722e9250433d1032805e33eb9ccaed54f91356046984bb9f1f80e3d8f。
- 原对象226d0f...仍保留在Git历史及对象路径，不覆盖、不删除；新旧对象除previous_chain字段外，解析后的其余内容完全一致。
- manifest只替换末端第268项引用和chain_tip；原始快照、前267项delta引用、来源编号及见证行均未改动。

## 三、修复证明与历史转换门禁

新增：
- docs/source-registry/repairs/terminal-delta-chain-repair-001.json：记录精确锚点、损坏manifest blob、旧/新末端对象、前一链头、两次独立复算结果及引入提交。
- scripts/registry_transition.py：仅在旧HEAD恰好因delta chain失败时，调用一次性终端修复验证；要求锚点在旧/新HEAD祖先链中，旧manifest blob精确匹配，快照不变，前267个delta引用不变，末端对象除previous_chain外逐字段相同，新previous_chain由有效前缀计算得出，新manifest必须通过完整load_pinned。
- tests/test_registry_transition.py：增加小型Git仓库端到端夹具，验证此类有证明的单末端字段修复可通过，其他历史替换/删除规则仍保持。

该特殊通道不放宽常规previous_chain检查，不接受任意链头，不跳过delta，不改源记录。所有不符合这一个证明形状的失败仍应拒绝。

## 四、当前提交及待验收

- 新对象先独立落位，证明文件单独提交，随后manifest修复提交；历史旧对象保持可读。
- manifest修复提交：22d6d86bdf005590fbbcf3fe074509339becd30e。
- 终端修复验证代码、测试随后提交：0e7fff2798f330e33845df7c345ab36c77098b6a、3a76567af2764248b16d270cc69e411f51427f99、540aaf0cbcbaaefbf5fdc4b322031d08cffbb6c8、8c6d4a6163caf447198830928a2e7133e086972d、ac61b07481086862c0b6bcf3508b0d533b2cdec7。
- 当前最新Actions run 53287271675仍为queued，五个job均未分配runner。上一修复manifest提交run 53287152139也仍queued。尚无新的CI执行结果。
- 因此本轮仅标记为REPAIR_CANDIDATE_SAVED / CI_PENDING；不能宣称工作树/固定提交双运行时、R2/R3回执、历史转换或完整Actions已经通过。

## 五、下一动作

1. 等待现有run 53287271675调度，优先检查foundation-records首个失败步骤及新增终端修复单元测试。
2. 若失败，读取精确日志，修正代码/测试后重新提交；不更改来源记录。
3. 若foundation通过，继续验收双运行时台账回放、修复历史转换、R2/R3回执、档案/位置索引、确定性排盘测试及所有桌面作业。
4. 完整Actions成功后再将SESSION-3566标为验收完成，并恢复SESSION-3565原计划的《口鉴撮要歌》前十页结构细化。

正式历史last_completed_work_unit仍为SESSION-2523、正式NEXT SESSION-2524、189 OPEN/P0=1、第三书门禁及生产排盘软件冻结均不变。该修复只涉及来源登记链的一个末端指针字段，不改变任何术理结论或研究状态。
