# SESSION-3565｜SOURCE-REGISTRY-R2增量链失配定位与非破坏性恢复门禁 R1

2027-01-02 · D8 · 承 SESSION-3564。目标：调查SESSION-3563/3564后Actions中foundation-records失败，定位确切的来源台账链断点；不擅自改写已发布的来源对象、历史记录或权威快照。

## 一、故障事实

- 远端main在SESSION-3563/3564研究记录及状态更新后，GitHub Actions的“Verify foundation records”均在python scripts/verify_project_state.py阶段失败。
- 错误栈：scripts/registry_compat.py的load()在第152行抛出ValueError('delta chain')，尚未进入后续来源消费者审计、双运行时回放、R2/R3回执和历史转换步骤。
- SESSION-3564对应Actions run 53285619048；foundation-records失败。Windows桌面、Windows打包、Linux窗口作业成功；Windows runtime parity当时仍在运行。
- 本轮两个研究记录文件及current-state导航更新均未改动SOURCE-REGISTRY manifest或其对象，故本次新增研究内容不是链断裂的写入原因。

## 二、精确断点

核对固定提交与对象：
- d8449513dd06a59aad1d01562506337f57db0280：267个delta；manifest的chain_tip=61f06d23ae51a03ba45519ad4a07b211bde6e2599fd02f7c9cd00f0381389b33；最后一个delta 3843292d8a06803905a30ecaf7d7e026b28ebbafe6c8dcb1f54a7488e4bf3ce3，其previous_chain=c76487291ff961c63e7ccd99fc0b1d5dc2124860e09482fd5289fbce3404d024。
- 按registry_compat.py明文公式SHA256("DLR-REGISTRY-R2\n"+previous_chain+"\n"+delta_sha256+"\n")，该最后delta处理后的链头应为78f87a3912e593b1928932422147a891505ad531bc8aa8b56196fb70c8389f92，与上述manifest链头61f06d...不一致。
- 后续提交df62a892268e3aebfc0b1071cedb38368964fa09新增第268个delta 226d0f1fa1535e3d8b5974047352c2ee596cc1b4ddb3ebf6d0a376965f46f174，其previous_chain取值为旧manifest的61f06d...。因此在按序回放第267个delta后，读取第268个delta时，previous_chain与计算链头78f87a...不符，触发delta chain。
- 第268个delta对象与其路径的摘要/字节长度已由读取工具核对；本轮未修改对象或manifest。

**定位结论（进一步追溯）**：第267个delta的错误链头是在提交1b362ebf7b86b817d483562d544855b27e52ae49中引入的。其前一提交f451e851461b40a433f2e921fbddf3885f81f94d仅暂存SESSION-3560临时delta，前态为266个delta、chain_tip=c7648729...；提交1b362新增第267个delta并将manifest chain_tip写为61f06d...，但按该delta实际SHA256对象384329...及其previous_chain=c764...重算应为78f87a...。随后957a02d24bff2f1d3aeb2c7d11ced0fe4e31700d将临时对象按内容摘要存储，实测其Git blob SHA与临时对象相同、内容字节完全相同；836a4837c47a0bd8fe00e9f2e1035a4f8c3dc318再移除临时路径。因此不是后续对象搬移改变了delta内容，错误已存在于1b362的manifest更新。提交df62...追加第268项时沿用61f06...，导致当前回放在第268项报错。已锁定错误引入提交及受影响delta；但为何写入器将chain_tip写成61f06仍未查明，亦未完成全历史双运行时重放。

## 三、不可越过的恢复门禁

1. 不得直接覆盖已发布的delta对象或重写既有source/witness行。
2. 不得删除delta历史、重置来源编号或用当前JSON逻辑数据生成未经授权的新快照。
3. 不得为了让CI变绿而放宽previous_chain校验、跳过失败delta、接受任意chain_tip或在校验中硬编码本轮hash。
4. 先核查df62前后提交、delta生成工具/写入步骤和既有恢复协议，查明chain_tip失配根因；确认是否存在可验证的精确前一有效HEAD。
5. 若需重封存或迁移，必须单独建立明确、可审查、可双运行时复算的迁移/修复规范；保留旧manifest、对象和失败记录，不混入学术研究条目。
6. 在精确HEAD的工作树回放、Python/Node独立回放、R2/R3固定HEAD回执、R3历史转换及完整Actions全部通过前，不宣称项目基础门禁恢复。

## 四、项目状态边界

- 本轮未修改docs/SOURCE-REGISTRY-R1.json、任何docs/source-registry/objects/*、OPEN问题台账、研究算法或排盘软件。
- 正式历史last_completed_work_unit仍为SESSION-2523；正式NEXT SESSION-2524；189 OPEN、P0 DLR-OPEN-0001、第三书门禁、共同研习/独立复读及生产排盘软件冻结保持不变。
- SESSION-3563、3564学术记录与研究导航均保留；当前实际研究导航临时转为本治理阻断。

## 五、下一工作包 SESSION-3566

在不改动权威来源数据的前提下，定向追查第267个delta的生成提交、实际写入工具、提交前manifest与Actions历史；确认chain_tip错误是生成器计算、并发写入、旧HEAD覆盖还是对象引用/链头混淆。取得确切根因后，制定独立的恢复方案和最小复现测试；若无安全且符合迁移契约的修复路径，保持失败状态并暂停新来源增量写入。只有基础门禁恢复后，才恢复SESSION-3565原计划的《口鉴撮要歌》前十页结构细化与文献实体对照。
