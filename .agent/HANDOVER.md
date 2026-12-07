# HANDOVER.md — 交接记录（只追加，最新的在最上面）

> 用途：**主对话**每次收尾记一条，下次开工先看最上面 3 条就知道「上一段干到哪、有没有半截活」。
> 别的会话读这里只为了解背景，**不改不写**（谁负责见 `AGENTS.md` 第 0 节）。
> 每条 5 行以内，写结果不写过程；过程在 git log 里，这里不重复。
> 只保留最近 8 条，更早的直接删掉——真正的历史看 `git log`，这里不是档案室。
> 一次任务只做被要求的事。顺手发现但没做的，记 `- 本次未做，留待下次：xxx`，下次一起处理。
> 写完记得 `python dev/agent_state.py` 刷新事实快照。

## 模板（复制这段改）

```
## YYYY-MM-DD · 主题
- 做了什么：
- 改了哪些文件：
- 怎么验证的：
- 本次未做，留待下次：
```

---

## 2026-12-07 · 1.4.11.0（未发版）：打码块悬浮/漏字修复 + 导出命名 + 三端出包
- 做了什么：①**根因**——这份材料是手机拍的申请表，整页带透视，检测头把相邻两行连成一个 L 形连通域；旧 `_split_rows` 横着一刀切出来的「段」一头压上一头压下，行带整体高出一行，打码块就浮到上一行（住址与证人两处**同因**）；②修法（两端同构）：切段**只用于识别裁剪**，报告矩形按真实墨迹给；切段后再把**整框也识别一遍**、两次结果互补（切段认得准姓名号码，整框认得准跨段住址省市）；墨迹范围**只扩不缩**（检测框掐字底，实测「何翠芳」框高 11.7pt、字高 26pt）；行距改取 **75 分位**并按 `0.80×pitch` 给**最小行高兜底**（原中位数被行内碎片拉低）；`_ink_env` 重叠判据从「碰到 1 像素」改成「压住 ≥35% 框高且 ≥40% 段高」，未压住时向下取最近段；③姓名遮罩右边界补到「姓氏之后连续汉字串」末尾（OCR 漏字时不再只盖半截）+ 0.18 字宽；身份证左右各补一字宽；新增「省+市」两级地址规则与「住址尾部兜底」；④导出命名：非连续页用顿号（英文逗号），只有连续段用 `-`（`[0,3]`→`第1、4页`，`[0,1,2]`→`第1-3页`）；⑤版本号三处统一 **1.4.11.0**（从 1.4.12.0 降回）。
- 改了哪些文件：`pdfmask_ocr.py`（切段/整框双识别、墨迹只扩不缩、pitch 75 分位、最小行高）、`pdfmask.py`（`_ink_env` 判据、`_name_rect`、`_id_rect`、`_page_tag`/`_merged_file_name`、省+市规则、住址尾部兜底、VERSION）、`version_info.txt`、`android/.../core/OcrEngine.kt`（同构：双识别、pitch 分位、最小行高、`ROW_SPLIT=true`）、`Detector.kt`（姓名/身份证范围）、`Tables.kt`、`PageExport.kt`、`MaskGeom.kt`、对应单测。
- 怎么验证的：原文档第 1、4 页叠加框目视——「杨利栋」三字全覆盖、住址盖住、身份证整条盖住且块压在字上不再悬浮；第 4 页「何翠芳」+ 身份证完整盖住。Python 侧 `test_ocr` / `test_name_rules`(44/44) / `test_no_false_positive`(0 误报) / `test_ocr_redact` / `test_addr_wrap`(12/12) / `test_hard4`(86/86) / `test_fp_extra` / 规则一致性全通过；安卓 `testDebugUnitTest` 158 项全通过。三端包均已产出并核对版本号 1.4.11.0（APK versionCode 1041100）。
- 本次未做，留待下次：**未发 Release**（用户明确要求）；APK 未安装到手机（需用户授权）；README/CHANGELOG 未动。

## 2026-12-07 · 1.4.12.0（未发版）：桌面端（Win+Linux）补齐按页导出；三端版本统一
- 做了什么：①桌面端新增「按页导出」——与安卓端 core/PageExport.kt 同一套规则：点选顺序=输出顺序、重复点取消、越界页剔除（`_sanitize_pages`），三种方式（合并 PDF / 每页 PDF / 每页图片）+ PNG/JPG，文件名同规则（`_第3页`、`_第3-1页`、>6 页 `_已选N页`，重名加 ` (2)`）；②界面是两列大缩略图（走 `/api/preview` 同一条渲染路径，`boxes=0` 不画标记框），全选/倒序/清空，未选禁用确认；③后端 `_build_page_export` 先写目标目录下临时文件夹、全部成功才搬进目标目录，任一步失败删干净；只打「要导出的那几页」的命中，页数多不再白等；④`/api/render` 新增 pages/mode/format，结果卡支持多文件（列文件名 + 打开文件夹）；⑤桌面 OCR 几何与安卓同构：移植 `_split_rows`（纸面 85% 分位×0.60、0.08 字高空白门槛、两段各到裁剪框两端）+ `_ink_bounds` 顶端屑墨补边（≥2 像素、最多 0.45 框高）+ 行距封顶改成「上边保住、只从下面收」；加护栏：检测碎成小块（字高中位数 < 框高中位数×0.5）时不做切分，宁可漏切不切错；⑥三处版本号 1.4.11.0 → 1.4.12.0。
- 改了哪些文件：`pdfmask.py`（`PAGE_*` 常量、`_unique_file`、`_build_page_export`、`/api/render` 分派、`_preview_jpeg(show_boxes)`）、`pdfmask_ocr.py`（`_split_rows`、`_ink_bounds` 补边、封顶、page_lines 切段识别）、`pdfmask_webui.py`（按页导出弹窗/网格/三种方式/结果卡多文件/英文词条）、`version_info.txt`、`android/app/build.gradle.kts`。
- 怎么验证的：①端到端冒烟（真起服务 → 上传真 PDF → 四种导出 → PIL 校验 PNG/JPG 尺寸、fitz 校验 PDF 页数）；②合并顺序：三页样品选 [2,0] 导出，文本层读出 PAGE-3 / PAGE-1；③文件名与越界：`[0,0,5,-1]` → dropped=3；④Python 测试：check_rule_parity_text（两端规则文本一致）、test_ocr、test_ocr_redact、test_no_false_positive、test_name_rules(44/44)、test_hard4(86/86) 全过；⑤真实两页夹具改动前后命中一致（第1页 name「杨刊栋」1 条、第5页 0 条），未因切行引入回归。
- 本次未发版：APK 1.4.12.0 已 `assembleRelease`（49.3MB，versionCode 1041200）**未安装**（用户在核验 1.4.11.0 现场，不能换包）；Windows/Linux 安装包未打包；README/CHANGELOG/站点版本未动。
- 本次未做，留待下次：①桌面端没有 `blankEdge`——横向 pad 是 0.85 字高，裁切边离字身够远，未复现「行首 1 被切掉半个」；若真机出现再补。②`test_hard3` 有 2 处姓名漏检（董叶珍 / 卢玲珍），是文本层规则 + 随机种子的既有问题，与本次无关，未动。③桌面端缩略图按页请求 `/api/preview`，几百页文档首屏会并发几十个渲染请求，暂未做串行/缓存，真实大文档再优化。

---

## 2026-12-07 · 1.4.11.0（未发版）：按页导出 + 拍照件漏打修复（切行/字顶/身份证首尾/预览一致/暗色页码）
- 做了什么：①新增「按页导出」（多选页合并 PDF / 逐页 PDF / 逐页图片，PNG/JPG，两列大缩略图）；②`splitRows` 重写（纸面 85% 分位×0.60 相对阈值、只看检测框内容范围、两段各延伸到 crop 两端、空白段门槛 0.08 字高）——两行挤成一个检测框时切开分别识别，第 1 页姓名「利栋」由此重新识别出来；③`CharLayout` 加「顶端屑墨」补边（`rowInk>=2` 就往上蹭，最多 0.45 字高）；④页级行距封顶改为「补过边的上边保住、只从下面收」，否则草字头会被封顶重新切掉；⑤识别裁切不再从字中间起止（`blankEdge`：首/末列有墨就往空白列退，最多 1.2 字高）——身份证号行首「1」就是被切掉半个才整字丢失；⑥打码余量抽出 `MaskGeom.pad`（上 16%/下 12%），预览与导出共用一份几何；⑦按页导出页码角标改死黑底白字+白描边；⑧新增 `RE_ADDR_STREET_NUM`+`ADDR_REGION_HINT` 兜「只剩路名+门牌」的住址，并把字段名前缀从匹配里剔掉。
- 改了哪些文件：`android/.../core/{OcrEngine,CharLayout,Detector,Tables,PdfMasker,MaskGeom(新)}.kt`、`core/PageExport.kt`(新)、`ui/{WorkScreen,PageExportDialog(新),HomeScreen,AppInfoDialog}.kt`、`App.kt`、`AppViewModel.kt`、`test/.../{PageExport,AddressChain,NameScan,SplitRows,CharLayout}Test.kt`；`version_info.txt`、`pdfmask.py`、`android/app/build.gradle.kts` 版本号一并 1.4.11.0。
- 怎么验证的：全量单测 158 项通过（含新 `SplitRowsTest`）；用真实页夹具跑产品几何（Robolectric 探针）+ 在原始页图上按命中重画打码块逐像素核对：第1页姓名「杨利栋」恢复命中且只露姓氏、住址命中、身份证 17/18 位被打码、第5页「郭艾平」行带上边从 1922 上移到 1885（草字头进块内）。
- 本次未发版：APK 已 `assembleRelease` 出包（49.3 MB），当前**没有设备连接**，待用户开无线调试/USB 后再装。发版（双平台+site+CHANGELOG）未做。
- 本次未做，留待下次：①拍照件里 DB 头偶尔对同一处出两个重叠检测框（226 高与 205 高），同一行文字被识别两遍 → 住址块偏宽（x512..2008）且部分行带偏高；治法：按「被另一个框几乎完全包住且宽度相近」去重，需真机/新夹具验证后再上。②桌面端 `pdfmask_ocr.py` 还没有 `split_rows`、`blankEdge` 与 9.1 路名门牌规则，两端几何尚未同构（`RuleParityTest` 只校正则，不校几何）。③第5页 `idcard` 只认出 16 位（末两位「30」在裁剪边界外），同属①的重复框问题。

---

## 2026-12-06 · 1.4.10.8：exe 数值版号补齐 + GitHub 历代安装包全量回填 + 双平台发版
- 做了什么：`version_info.txt` 的 `filevers`/`prodvers` 从 `(1,4,10,6)` 补到 `(1,4,10,8)`（此前 exe 显示 1.4.10.7、winget/杀软读到的却是 1.4.10.6）；GitHub 公开仓库把 `v1.3.0` 起 31 个版本、102 个附件全部补齐（此前只有最后三版有安装包，老用户检查更新会因缺包走不下去）。三端出包并同版本发布。
- 改了哪些文件：`version_info.txt`、`pdfmask.py`、`android/app/build.gradle.kts`、`CHANGELOG.md`、`release/v1.4.10.8/RELEASE-NOTES.md`、`site/{index.html,en/index.html,assets/site.js,build_en.py}`、`.github/workflows/linux-appimage.yml`（CI 只兜底：Release 已有 AppImage 就跳过上传，别再 `--clobber` 覆盖本机产物）、`dev/publish_github_release.py`（附件过滤补 `.appimage`）。
- 怎么验证的：`FileVersion` 与 `FileVersionRaw` 均为 1.4.10.8；自检全过、两端规则文本一致、`test_release_digest`/`test_release_stamp` 通过；exe 冒烟 260 项无残留；AppImage 冒烟 200；GitHub 5 个附件 digest 与本机 sha256 逐项一致；Gitee v1.4.10.8 五个附件齐全，`v1.4.10.7` 仍留（前两版）。
- 流程变更（用户 2026-12-06 定）：**历史附件回填走 GitHub Actions 内部复制**（runner 拉私有旧库→传新库，7 分钟搬完 3.0 GB、平均约 7 MB/s），比本机走加速站（640 KB/s）快一个量级；**加速站不转发鉴权头，私有库附件走不了公网节点**。
- 本次未做，留待下次：①GitHub 上 `pdf-privacy-masker-legacy`（私有、装着原始历史、壳子还在）仍待用户网页删除，`delete_repo` 权限当前令牌没有；②Cloudflare Pages 需用户在后台重新指向新仓库；③`dev/build_appimage_local.py` 首次在 WSL 冷启动时会静默复制失败（drvfs 未挂载），重跑即可，脚本可加"失败重试一次"。

---

## 2026-12-06 · 1.4.10.7：打码覆盖率修复（墨迹测量/同行对齐/块尺寸）+ 两端同构 + 双平台发版
- 做了什么：打码框改为量真实墨迹（框上下 0.85 倍字高内 Otsu 找纸/墨分界）→ 同一视觉行的块统一上下边界 → 马赛克块 0.42→0.75 字高、压平 0.42 → 只留上 16%/下 12% 外扩（左右 8% 会切半邻字，去掉）。规则侧：出生年份放宽 2~4 位、结构锚点取名、长号码左右留 0.45 字高。安卓同步块尺寸/FLATTEN/上下外扩，OCR 字符框补偿 12%→16%。
- 改了哪些文件：`pdfmask.py`（`_ink_env`/`_snap_line_bands`/`_mask_pad` 重写，`_mask_env` 在 redact 与预览同序调用）、`pdfmask_ocr.py`（`_otsu_thr`/`_ink_bounds`，行高封顶 0.68→0.92）、`PdfMasker.kt`、`OcrEngine.kt`、`dev/selfcheck.py`（纹理判据改灰度标准差）、`CHANGELOG.md`、`version_info.txt`、`build.gradle.kts`、新增 `dev/build_appimage_local.py`。
- 怎么验证的：8 份版式各不相同的样本按「块外 2pt 内原稿有墨且成品仍是墨」统计，新版露字全面减少或持平、过盖未增加（最难样本 30→19）；自检 91、姓名 44/44、地址折行 12/12、盲测 54/54、两端规则一致全过；exe 与源码处理同一文件字节数一致。GitHub/Gitee 三端附件已核对，CI 全 success，邮箱无失败通知。
- **流程变更（用户 2026-12-06 定）**：Linux AppImage **改由本机 WSL 构建**（`python dev/build_appimage_local.py`，走 `/root/pdfmask-build` + `/root/venv312`），不再等 GitHub Actions；CI 的 `linux-appimage.yml` 保留作兜底，发版时不必再 `--wait-ci`。
- 本次未做，留待下次：①「乙方签字：×××」这类**签字行**不在角色词表，整名漏打（既有行为，非本版引入）；②桌面端没有 gender 规则，安卓有 `Kind.GENDER`，两端口径不一致。

---

## 2026-12-06 · 本机 WSL Linux 构建环境搭好（一次性，未发版）
- 做了什么：装好 WSL 2.7.14 + Ubuntu 22.04.5（glibc 2.35，装在 `D:\WSL\Ubuntu-22.04`），Python 3.12.16 venv，构建出 1.4.10.6 的 AppImage 并冒烟三关全过；产物已回拷到 `dist/PDFPrivacyMasker-1.4.10.6-x86_64.AppImage`（80,001,528 字节，SHA256 `cc8ce20496f503142fe1ca8ee7c718b93ed3a9646ef88feae7c2a50640798ea4`）。
- 改了哪些文件：仅新增 `dev/wsl-linux-build.md`（可照抄的一条构建命令 + 环境 + 坑）和本条交接；业务代码、现有文档、版本号、CI 全部未改，未 commit / push / 打 tag / 上传。
- 怎么验证的：`bash dev/build_linux_appimage.sh --smoke` 通过（`--about`、`--ocr-check`、首页 HTTP 200）；AppImage 直接 `--about` 打印 v1.4.10.6；`ldd --version` = 2.35；Windows 侧复核 SHA256 与 WSL 侧一致。
- 本次未做，留待下次：这只是本地环境，没有发版；以后 Linux 包是否改成本机构建、要不要停 CI，由主对话定。环境细节见 `dev/wsl-linux-build.md`。

---

## 2026-12-05 · 1.4.10.5：姓名判据三层结构（接在 1.4.10.4 之上）+ 三端发版
- 做了什么：把 1.4.10.4 的「黑名单补丁」升级成结构判据——L1 词黑名单（NAME_FALSE 扩到 213 词）→ L2 末字约束（NAME_TAIL_HARD 任何长度、NAME_TAIL_ROLE 三字及以上）→ L3 首字+名用字。`strong` 只认「标签/角色词+冒号逗号」，只放开 OCR 混淆首字（主/玉/壬，限 2~3 字）。另修「申请人申请回避」整串误遮、「张伟先生与李静女士」错位（RE_NAME_HONOR 加左边界）、称谓多咬一字。
- 改了哪些文件：`pdfmask.py`（`_name_ok` 统一入口，prose/bare/suspect 全部改走它）、`Detector.kt`（`nameOk` 同构）、`Tables.kt`（5 张新表）、`dev/test_name_rules.py`（32→44 项）、`dev/check_rule_parity_text.py`（覆盖 6 表+3 正则）、`docs/03` 第 2 节、`CHANGELOG.md`、`site/*`、`version_info.txt`、`build.gradle.kts`。
- 怎么验证的：44/44 正负例通过；`blind_test` 姓名 54/54=100%；parity 6 表 + 3 正则全同形；golden 37 条未变；新 exe 用 `--cli` 实测——「张伟」→张、「王建国」→王、「申请人申请回避/付款人/常委/向往/申报」原样保留、「主建国」→主。
- 发版：tag `v1.4.10.5`；GitHub 5 个资产（exe 74.52MB / apk 46.96MB / AppImage 88.28MB / 两个 SHA256）；linux-appimage、selfcheck、pages、mirror-gitee 四条流水线 success；Gitee 三端齐全、`/releases/latest`=v1.4.10.5、`--verify-order` 通过；线上官网已是 1.4.10.5。
- 本次未做，留待下次：手机仍未连接，1.4.10.5 未装机；手写签名仍不识别（已知限制）。

---

## 2026-12-05 · 1.4.10.4：姓名误遮/漏遮 + 扫描件像素级脱敏
- 做了什么：按通用规则（不是针对单份文档）修四类问题——① 公文虚词/角色词被当姓名（陈述/回避/时候/申请）→ 136 词整词黑名单；② 证人、记录员、仲裁员、法定代表人等标签缺失导致姓名漏检 → 补齐；③ 装订边切掉行首字（请人：/裁 员：/记录 员：）→ 残缺标签容错；④ 住址跨行只遮半截 → 续行放行「市/区/县…」。另把桌面端 `apply_redactions` 从 `IMAGE_NONE` 改为 `PDF_REDACT_IMAGE_PIXELS`，扫描件内嵌原图真正抹除（已验证提取内嵌图读不到原文）。
- 改了哪些文件：`pdfmask.py`、`pdfengine.py`、`Tables.kt`、`Detector.kt`、`build.gradle.kts`、`version_info.txt`、`site/{index.html,en/index.html,assets/site.js,build_en.py}`、`CHANGELOG.md`、`test/rules_golden.json`；新增 `dev/test_name_rules.py`（32 项通用回归）、`dev/check_rule_parity_text.py`（两端词表/正则文本级一致性）。
- 怎么验证的：`test_name_rules` 32/32、`test_no_false_positive` 0 误报、`test_fp_extra`/`test_hard2`/`test_hard25`/`test_hard3`/`test_hard4`（86/86）全过；`selfcheck.py` 全部通过；`check_rule_parity_text` 三项同形；exe 冒烟 260 项、无残留；APK 构建成功并归档 `release/v1.4.10.4/`。
- 环境坑（下次直接用）：本机 `gradle test` 因 AGP/Kotlin 测试类路径为空（build/classes 不存在）必然 ClassNotFoundException，CI 也不跑 Android 单测 → 用 `check_rule_parity_text.py` 兜底；构建必须 `--no-daemon --max-workers=1`，否则 AAPT2 daemon 启动失败。
- 本次未做，留待下次：手机未连接（adb devices 为空），没装 1.4.10.4；手写签名仍不识别（已知限制）。

---

## 2026-12-05 · USB 装最新版 + 历代安装包全量归档
- 做了什么：USB 调试覆盖安装 v1.4.10.3 到手机（原 1.4.10.2，install Success，`versionName=1.4.10.3` 已复核）。把缺失的 38 个 exe/apk/AppImage 取回，落到 `release/<tag>/`。
- 取回来源：10.2/10.3 走 Gitee 直链（约 2 MB/s）；其余 38 个走用户提供的 `https://ghgo.de5.net/` + GitHub release 直链，28 线程并发、断点续传、每 5 秒报速；1.4.9.0 从 `AgentBridge` 直接复制。
- 结果：GitHub 上 58 个二进制附件、覆盖 27 个版本，本地全部齐全且逐文件大小与 API 一致，共 3.11 GB。v1.4.7.5 官方只有 apk，没有 exe。
- 长期约定：以后打包上传两端后**不许删本地安装包**（已写入用户级 MEMORY.md）。`release/` 不进 git，3 GB 归档别误提交。

---

## 2026-12-04 · Release 正文末尾统一「返回 README」
- 做了什么：Release 正文末尾加中英各一句「返回 README」并给完整链接，以后每次发版自动带；已回填 v1.4.10.3 的 GitHub 与 Gitee 正文。
- 改了哪些文件：`dev/release_stamp.py`（新增 `README_URL`/`readme_footer`/`with_readme_footer`，`stamp_body` 出口统一调用，幂等）、`dev/sync_gitee_releases.py`（新增 `ge_body`，Gitee 侧把 README 链接换成本站，创建与更新两条路径都走它）。
- 怎么验证的：`test_release_stamp` 6 项 + `test_release_digest` 全过；线上 GitHub 7770 字符 / Gitee 7758 字符且含 gitee 链接；提交 `ee1f4e1` 的 selfcheck、mirror-gitee 均 success，邮箱无失败通知。
- 本次未做，留待下次：工作区有未跟踪的根目录 `index.html`、`docs/img/{before,after}.jpg`，非本任务产物，未动。
