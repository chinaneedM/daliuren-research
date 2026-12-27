# SESSION-2834｜注册表摘要前向修复与自测

- 基线：b2b2dfcfc831f0c4d6622e2a90f2339c2d0fc6fb
- 发现：SESSION-2833新增delta对象在当前工作树中内容完整，但临时SHA-256计算实现常量表漏项，导致文件名/manifest摘要并非标准SHA-256；CI的registry object integrity与Windows回归均捕获。
- 修复：不改delta JSON正文，不重写历史快照。按标准SHA-256重新计算原始UTF-8字节，校验长度15673 bytes，正确摘要为 04e4dd09dd14d781a8e8139e9da677d7f4153d4e74f8efbd2b547590aec23b65；更正manifest末项、链头、数据文件路径及current_work_files路径，并删除错误寻址文件。
- 自测：SHA-256("abc")=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad；SHA-256("a"重复1,000,000次)=cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0，均与标准向量一致。
- 附带修正：SESSION-2833测试所需catalogue_match.volumes=6、booklets=24字段补入数据文件；最近delta测试保留非空唯一见证ID、corrections数组及链完整性断言，不再固定尾部ID。
- 历史边界：父提交 b2b2dfcfc831f0c4d6622e2a90f2339c2d0fc6fb 仍保留此前错误delta地址；本修复是前向更正，不改写/强推历史。该提交的历史迁移门禁可能因读取父提交而失败；以其后继提交的有效父端点迁移验收为准。
- 研究状态：1943澤存书库目录与NCL-06570的高度书目匹配及未证边界不变；189 OPEN/P0=1、历史NEXT=SESSION-2523、软件冻结不变。
