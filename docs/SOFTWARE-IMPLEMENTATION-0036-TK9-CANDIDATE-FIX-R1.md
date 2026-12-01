# SOFTWARE-0036 Tcl/Tk 9 Windows 候选审计故障修复

2026-12-01。精确HEAD 3e7815811ea3773880b509e4a7a79a7f6ae8d29c [Actions 46603661001](https://github.com/chinaneedM/daliuren-research/actions/runs/46603661001) 四项基线成功、候选任务失败；818工作路径完整。候选job 142490875314 日志显示 Python3.14全量223/223，3.11/3.14各生成731指纹，双向 DLR_RUNTIME_PARITY_OK 731 12 file replays。候选PyInstaller构建本身成功，但审计 ValueError: Missing candidate runtime: ['tk90.dll']，尚未进入冻结EXE启动测试。并非排盘结果不一致；不晋升候选。

直接核查CPython v3.14.10 [tcltk.props](https://github.com/python/cpython/blob/v3.14.10/PCbuild/tcltk.props) 和 [Windows MSI清单](https://github.com/python/cpython/blob/v3.14.10/Tools/msi/tcltk/tcltk_files.wxs)，Tk9真实文件名tcl9tk90.dll，Tcl90.dll及libtommath.dll、zlib1.dll均属于该构建的依赖。先前审计错误假设tk90.dll，本轮修正并新增2个单测。核对CPython官方二进制依赖标签tcltk-9.0.4.0、commit 907f3f4de820cb74fc8fb4431a39beae4c690915的amd64/bin四个文件的Git blob和字节数；从官方源依赖tcl-9.0.4.0补libtommath/LICENSE和compat/zlib/LICENSE，区分CPython自身zlib-ng静态依赖。构建输出新增真实原生文件名、四个Tcl/Tk依赖的Git blob身份比对，候选清单若存在身份不符仍须独立核查，promotion_allowed始终false。失败后也尝试上传已生成的非二进制证据，避免信息丢失。不改变核心、数据、文件格式，不对外发布候选二进制。许可证全量和实际候选文件身份未终验。

NEXT SOFTWARE-0037：核本轮精确HEAD五项CI及候选冻结EXE，若失败优先修复；下载候选证据检查四个Tcl/Tk实际文件身份、未知原生文件及许可，满足后晋升3.14维护构建并复核ZIP。G04/G01/G06仍待验收。104 OPEN/1 CLOSED，独立备份不变。
