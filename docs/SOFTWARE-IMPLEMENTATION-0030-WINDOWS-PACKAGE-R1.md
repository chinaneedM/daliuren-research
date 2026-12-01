# SOFTWARE-0030 M07 Windows 打包与截图修正

2026-12-01。基线 c9e682cbab548a07605b53f7ffb1f58b2342d363 [Actions 46598733735](https://github.com/chinaneedM/daliuren-research/actions/runs/46598733735) 完整成功，Ubuntu 205/205、Windows 6/6，Windows 与 Linux Xvfb 实际窗口均 DLR_TK_SMOKE_OK。下载 artifact 15462608351 的 ZIP 并实际打开其中1280×900截图：四课三传顺序清楚，十二宫固定正方形，但部分宫位首行及双遁文字横向裁切。旧烟测没有检查文字所需尺寸，不能据旧成功判定视觉验收。修复为完整术语的五行布局、按单宫可用尺寸调整字体，最小窗口改1000×740；烟测新增默认与缩放后全部12宫实际所需宽高不大于显示宽高的断言。新截图须再打开复核。

新增 Windows x64 PyInstaller 6.16.0（[官方版本说明](https://pyinstaller.org/en/v6.16.0/CHANGES.html)）onedir windowed 打包入口，显式收集daliuren数据及tzdata完整包；ZIP内含EXE和_internal，需整体解压，不是单文件。构建记录Git SHA、Python和实际依赖freeze，ZIP附SHA256；主依赖固定，runner及间接依赖未完全锁定，不能宣称字节级可复现。CI从ZIP解压到仓库外目录，启动实际冻结EXE --self-test，校验96节气、实际Tk窗口、日期时区、两候选、课盘JSON往返及尺寸，输出标记和退出码；成功才上传ZIP、校验值及标记。选用onedir优先资源稳定及易诊断，不签名、不正式发行、不修改规则。不宣称在用户物理机已验证。第三方许可证与最终发布合规仍待核。

新提交精确HEAD CI待核。自定义节气表导入、图形化课例复算及差异入口仍未完成。104 OPEN/1 CLOSED，P0原版合法取得，独立备份未核不变。软件仍不作预测断课。

NEXT SOFTWARE-0031：核四项CI，任何失败优先修复，打开新截图、核冻结EXE自测和ZIP产物；通过后推进自定义历表和课例复算/差异界面、发布说明及范围验收。若用户需要先试用则提供核验后的真实产物，不把测试版误称最终完成。
