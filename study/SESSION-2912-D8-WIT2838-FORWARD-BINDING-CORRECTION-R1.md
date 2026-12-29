# SESSION-2912　WIT2838来源错绑的前向勘误

2026-12-29 · D8 · 承SESSION-1382、2890、2911。

## 固定提交证据

HEAD `9fc2f1fabecef38f40c42411abe130447fd248f2`；tree `8273c832d1027dc1cf164c9f77090635b8a2c3ee`；run [52487312253](https://github.com/chinaneedM/daliuren-research/actions/runs/52487312253) 的 foundation-records job 162376460867 已成功，607 tests，R3及消费者准入审计PASS。回执 DLR-TARGET-BINDING-2911 实际回放202个增量及230个绑定，确认当前行而非旧快照仍是 SRC0019《六壬眎斯》；URL、provider、SESSION-1382 均指《六壬拃河棹（银河棹）》。SRC0750现存题名为《六壬拃河棹（银河棹，同治元年重镌题识电子录文）》。固定回执链头 `643ded6f9785d42f57edcccccc920190b36b9d882c435056017022b1ec7567f1`。

## 勘误与边界

唯一变动 WIT2838.related_source: DLR-SRC-0019 → DLR-SRC-0750。before/after全值记录在追加对象 `5fb6b304518f0f6b781d2d839ea10e193e4c7c80dd9b501d423964e20016f35b.part`，原快照、202个前序增量、见证ID、URL、provider、facts_checked、limits、rights、日期及证据等级全保留。来源总数756、见证总数7099不增减；改绑不表示Libokang与gushu.net.cn底本相同，不裁作者或年代，不追加原图证据。新增目标绑定断言，待本提交CI验证。首次定向读取者审计失败保留原记录，随后按治理契约审查登记，固定HEAD回放成功。

## 复查与续接

检查新CI的 DLR-TARGET-BINDING-2911 与 REGISTRY-TRANSITION 回执：单增量、来源/见证数不变、目标绑定SRC0750。继续2909–2910未决：479高清字形、戊子寅蛇与常规丑未贵冲突、鬼救有路条件、乙庚同边异参照；北大/A01459/秘本原页、焦竑、孙氏42章；银河棹非子巳戌人遁、七体子丑寅、06553/大文堂/北大/日本本、类集清钞、宝鉴33、粹言四/七、兵占辛丑、天津丁未七、郑表278、类集入宫表源。历史NEXT、189 OPEN/P0、复读前沿、第三书与软件冻结不变。

## 跨运行时输出补记

run 52487312253 的 Windows runtime parity job 162376460630 在 test_target_binding_receipt 输出非ASCII中文至cp1252控制台时失败（其他四作业成功，Linux完整定向回放已取得）。将CLI与测试回执统一为ASCII安全的JSON转义输出，新增ASCII及解析后完整值相等断言；不更动回放逻辑、台账数据或任何证据等级。失败记录保留，新HEAD需全量CI。

## 2026-12-29 续验收：纯勘误增量的旧测试缺陷

run 52488174516（HEAD c55c65ea2171e91bc785a8ce3d76990314d47665）中 Linux foundation-records 162379346624、Windows runtime parity 162379346899 均已输出当前 WIT2838→SRC0750、完整可逆ASCII回执；双平台回放、内容摘要与链式端点通过。但两平台同一旧测试 test_source_registry_recent_delta_chain 的 assertTrue(witness_ids) 失败：本次合法纯勘误增量恰无新增见证。现依 registry_compat.apply 原有契约，将旧测试检查改为 entries/external_witnesses/corrections 三类至少一类非空，并保留字节/摘要/链及新ID去重检查；增设纯勘误保数、空增量拒绝两项独立兼容测试。未改生产加载器、台账、勘误前后值、历史NEXT及软件冻结。不冒充原失败运行全通过，新CI待验。
