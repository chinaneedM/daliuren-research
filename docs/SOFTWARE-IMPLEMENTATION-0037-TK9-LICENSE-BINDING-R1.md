# SOFTWARE-0037 Tk 9 原始二进制发行许可证绑定

2026-12-01。精确基线 baab1001ce0c62328433202aafac144a10e3062c [Actions 46604308817](https://github.com/chinaneedM/daliuren-research/actions/runs/46604308817) 四项旧基线成功，候选job 142493076222再次完成225/225测试、731指纹一致、两运行时各12完整文件严格复算，19个原生文件名均与已知组件相符，四个Tcl/Tk DLL Git blob/字节身份完全匹配CPython官方tcltk-9.0.4.0 amd64二进制。构建成功但审计停于Missing installed Tk license，旧Tk8路径 _tk_data/license.terms 不适用于实际候选。未启动冻结EXE，不晋升。实际下载证据artifact 15465781478，读取两个manifest各731条且字节一致，SHA256 81e14972360b6de9fee667f9b2e25575bc61c45fe6572a297bbefc44fcbe88fd；BUILD-MANIFEST精确HEAD、Python3.14.10/PyInstaller6.22.3对应。822路径完整，104 OPEN/1 CLOSED一致。

本次不降低许可门槛。直接从同一官方二进制commit 907f3f4de820cb74fc8fb4431a39beae4c690915 的amd64/tcllicense.terms、amd64/tklicense.terms取得原始发行许可；纳入SOURCE、原始Git blob校验，.gitattributes禁止换行转换。两个许可必须与原始blob一致，四个二进制身份全部匹配，未知DLL明确阻断。安装目录可有补充许可副本，但不再依赖Tk8特定路径。新增原始许可身份测试。候选CI仍仅上传非二进制证据，不改变规则、数据、文件格式或旧版包。新HEAD待五项CI及实际冻结自测，不宣称故障终验完成。

NEXT SOFTWARE-0038：核精确HEAD五项CI，失败先修复；候选冻结EXE、自测、19原生与全部许可证据符合后晋升维护运行时，实际ZIP复核并完成R1验收矩阵。104 OPEN/1 CLOSED、独立备份不变。
