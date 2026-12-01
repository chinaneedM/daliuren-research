# SOFTWARE-0038 维护运行时切换至正式自用研究构建

2026-12-01。精确基线 8b9c767b711e4397ded75a44808f307068bdeaa0 [Actions 46604791764](https://github.com/chinaneedM/daliuren-research/actions/runs/46604791764) 五项全部成功；Ubuntu226/226、Windows适配9/9、存储7/7、双平台实际窗口、旧包冻结EXE及3.14候选冻结EXE均通过。候选job142494718045 全量226/226、731指纹一致、两运行时各12份严格复算。下载候选证据artifact15465930285，实际两个manifest字节相同（SHA256 81e14972360b6de9fee667f9b2e25575bc61c45fe6572a297bbefc44fcbe88fd），NATIVE-INVENTORY19原生、20许可/来源、45微软DLL移除、0未知DLL、四项官方Tcl/Tk身份全部匹配，BUILD-MANIFEST精确提交及3.14.10/PyInstaller6.22.3，frozen-self-test.txt为DLR_FROZEN_SELF_TEST_OK。仅证据归档，未取得候选ZIP本体，不宣称对候选ZIP逐文件外部核验。826工作路径完整、104 OPEN/1 CLOSED一致。

自主晋升3.14.10普通GIL Windows x64为自用研究构建基准（非正式公开发行）。固定已实测构建依赖版本，Windows窗口和打包切换至3.14.10；旧3.11.9仅用于历史兼容测试，Ubuntu仍保留3.11验证。保留五项CI，原候选任务变为双向运行时兼容及全量回归，不重复打包。独立研究构建入口复用严格候选审计，明确19项原生文件名（含.pyd）、必要资源、官方身份、未知项拒绝；实际ZIP新增校验外层SHA256、提交/运行时、原生/许可清单与逐项哈希、四项官方身份、两份原始发行许可及资源，ZIP解压冻结自测仍必须通过。旧README过时的未实现/未验收描述已更新。项目公开发行许可、代码签名、用户物理机和不同DPI仍未验收；依赖清单非完整SBOM，未声称法律认证。时区数据及排盘算法不变。

NEXT SOFTWARE-0039：核0038精确HEAD五项CI、DLR_RESEARCH_ZIP_VERIFIED与冻结自测；下载真实维护版ZIP独立核验SHA256、19原生及全部许可文件，复核证据及R1矩阵；处理剩余真实缺陷后冻结限定范围最终验收、恢复指南研习准备。不提前美化，不将史证P0/私人备份未核变成已解决。104 OPEN/1 CLOSED不变。
