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

## 2026-12-19 · 1.4.12.13：安卓端补齐医疗落款/对话称呼/票据降噪三项
- 做了什么：安卓 `Tables.kt` 新增 `RE_NAME_MEDIC`、`RE_DIALOG_CALL`；`Detector.kt` scanLine 同步医疗落款与对话称呼（含头像单字粘连取右对齐真名）、`scanNamesProse` 加票据/印章行两字叙述姓名抑制；`NameScanTest` 补 3 个用例。
- 改了哪些文件：android Detector.kt/Tables.kt/NameScanTest.kt、CHANGELOG、release/v1.4.12.13/RELEASE-NOTES.md、docs/19、version_info.txt、build.gradle.kts、站点与 WinGet/scoop 清单；版本号 1.4.12.13（普通小修进一位）。
- 怎么验证的：安卓 `testRegularReleaseUnitTest` 全过（NameScanTest 20 项，含新增 3 项）；`release_gate.py` 全过、`check_five_channels.py --tag v1.4.12.13` 五渠道全绿；`test_release_digest.py` 通过。
- 本次未做，留待下次：强透视/大角度斜拍、双栏列切分、手写批注、低置信度提示界面（版面/新 UI 方向，待定方案）。

---

## 2026-12-19 · 1.4.12.12：第三轮遗留项全修（OCR 预处理 + 规则补漏 + 安卓三项）
- 做了什么：新增带色底纹/彩色页漂白预处理（淡蓝证件底、黄底低清翻拍、彩色聊天截图、内嵌浅蓝证件图），阴影页改宽分位门控（斜拍简历）；修内嵌图区域矩形类型被吞导致 0 框；邮箱/住址补 OCR 右侧余量；聊天称呼、医疗落款、住址兜底护栏、票据印章行两字叙述姓名抑制；安卓文字层补复姓折行/粘连手机号拆分/电话标签折行。
- 改了哪些文件：pdfmask.py、pdfmask_ocr.py、android Detector.kt/NameScanTest.kt、dev/test_name_rules.py、CHANGELOG、release/v1.4.12.12/RELEASE-NOTES.md、docs/19、站点与 WinGet/scoop 清单；版本号 1.4.12.12（多枚 P0 按规则进两位）。
- 怎么验证的：test_name_rules 122/122、无隐私误伤 0、fp_extra 0、addr_wrap 12/12、parity；selfcheck 全过（含刁难4 86/86）；安卓 testRegularReleaseUnitTest 全过（NameScan 17）；release_gate 全过、五渠道全绿。
- 发版补记：Gitee Release 累计到 51 个后列表接口 page=1 不再含最新版，`sync_gitee_releases.py` 已改分页并把该坑记入 docs/07；GitHub 四附件/Gitee 四附件在线 200、verify-order 通过。
- 本次未做，留待下次：强透视/大角度斜拍、双栏列切分、手写批注、低置信度提示界面；安卓未同步聊天称呼/医疗落款/票据降噪三项规则。

---

## 2026-12-19 · 1.4.12.10：Rev8 复核 + 第三轮可落地项 + 桌面批量汇总可点击切换
- 做了什么：企业名拦截正文词/某某前缀；到庭句式与并列姓名修复；占位姓名整名打码；签字误报收敛；内嵌图片区域 OCR、表格粘连手机号+身份证拆分、联系电话跨行、复姓折行、长号码右边距；补职工/体检编号标签；桌面批量汇总条按 docId 点击切换（新增 /api/doc）；版本号规则写进 docs/07（自 1.4.12.10 起，大问题可进两位）。
- 改了哪些文件：pdfmask.py、pdfmask_ocr.py、pdfmask_webui.py、android Detector/Tables/NameScanTest、test_name_rules.py、rules_golden.json、CHANGELOG/RELEASE-NOTES/docs18/HANDOVER/STATE。
- 怎么验证的：test_name_rules 119 项、no_false_positive、fp_extra、addr_wrap、parity、release_digest、release_gate、安卓 NameScanTest + RuleParityTest、五渠道自检。
- 本次未做，留待下次：强透视/阴影/低清翻拍、彩色聊天截图、双栏列切分、复杂底纹证件 OCR（第三轮 P1/P2 版面项）；R20 合成宽字距证件图 OCR 仍未读出。

## 2026-12-19 · 1.4.12.9：安卓批量导入「本批 N 份」列表与逐份切换
- 做了什么：安卓端批量导入多份 PDF 保留完整本批列表（文件名 + 待识别/✓处数/✕，当前高亮）；点任一项切回该份并停在该份（`batchAuto=false`），可单独勾选/修改/按页导出；切换、单文件导入、恢复草稿、回首页清批次，避免旧批次串进新文档；失败项留在列表可点选重试。
- 改了哪些文件：安卓 `AppViewModel.kt` / `App.kt` / `WorkScreen.kt`（新增 `BatchStrip`）；`docs/17-安卓批量导入本批列表处理记录.md`、`CHANGELOG.md`、`release/v1.4.12.9/RELEASE-NOTES.md`、`version_info.txt`、`build.gradle.kts`、站点与 WinGet/scoop 清单。
- 怎么验证的：`compileRegularReleaseKotlin` 通过（仅既有警告）；`release_gate.py` 全过；可编辑的安卓真机界面未操作（设备边界：只装 APK 不启动，需用户明确授权）。
- 本次未做，留待下次：桌面端（Windows/Linux）批量汇总条加点击切换（本轮只要求安卓端）；双栏扫描件 OCR 长邮箱/手机号误读、双栏折行地址右栏承接等既有待办不变。
- 本次无外部 ZIP 反馈包。

---

## 2026-12-19 · 1.4.12.8：复核包 v1.4.12.7（姓名框右扩 + 极端场景二轮）修复
- 做了什么：按 ZIP `PDF打码_测试与Issue_20261219` 修复姓名框右扩（两端删除 `e+4` 吞字循环与 `3.2` 封顶、OCR 末字窄框补偿+下一字 x0 硬上限、共用边界函数）、占位姓名识别与「到庭」误判拦截、极端场景二轮 ISSUE-01~04（跨行标签护栏/字母前缀就医编号/车牌语境「车牌号·号牌」/并列末位剥动词）；ISSUE-05/06 记待办。
- 改了哪些文件：`pdfmask.py`、安卓 `Detector.kt`/`Model.kt`/`Tables.kt`/`OcrEngine.kt`、`NameScanTest.kt`、`dev/test_name_rules.py`、`docs/16-复核包v1.4.12.7处理记录.md`、`CHANGELOG.md`、`release/v1.4.12.8/RELEASE-NOTES.md`、`version_info.txt`、`build.gradle.kts`、站点与 WinGet/scoop 清单。
- 怎么验证的：桌面自检全过、姓名规则 103/103（文字层+OCR 姓名框硬约束）、误伤 0、hard2/3/4 全过、两端规则文本一致；安卓 `NameScanTest`(15)+`RuleParityTest` 全过；`release_gate.py`/`check_five_channels.py` 五渠道全绿；本地副本已同步 1.4.12.8。
- 本次未做，留待下次：ISSUE-05 双栏扫描件 OCR 长邮箱/手机号个别字符误读；ISSUE-06 双栏折行地址右栏纵向承接；商店 MSIX 1.4.1208.0 待账号本人上传 Partner Center；WinGet PR 待提。
- 归档：本次 ZIP 已解压处理，发版完成后压缩归档到 `D:\_zip_archive\`。

## 2026-12-19 · 1.4.12.7：复核包 v1.4.12.6 Rev7 修复 + 企业名称识别与替换
- 做了什么：按 ZIP `v1.4.12.6_复核_20261218_Rev7` 落实 20 条：修普通法律词/跨行姓名碎片误判、补「姓某名」识别与安卓姓名框宽度、补安卓导出返回/草稿询问/进度含文件名/全屏撤销/查看效果预览、姓氏三级范围（本页>本文档>全局）、替换模式说明、关于文案；新增企业名称识别与 `A公司/B集团/C分公司`、`〔企01〕` 替换，默认先问并建议打码。
- 改了哪些文件：`pdfmask.py`、`pdfmask_webui.py`、安卓 `Detector.kt`/`Model.kt`/`Tables.kt`/`AppPrefs.kt`/`AppViewModel.kt`/`WorkScreen.kt`/`JobPanel.kt`/`AppInfoDialog.kt`/`ReplaceDialog.kt`/`Fmt.kt`、安卓单测、`dev/test_name_rules.py`、`docs/15-复核包v1.4.12.6处理记录.md`、`CHANGELOG.md`、`release/v1.4.12.7/RELEASE-NOTES.md`、`version_info.txt`、`build.gradle.kts`、`使用说明.txt`、站点与 WinGet/scoop 清单。
- 怎么验证的：桌面自检全过、姓名规则 55/55、误伤 0、两端规则文本一致、发布正文解析全过；云端 4 份误判样本 0 命中、跨行姓名合并、企业样本 4 家全中且三模式导出/预览正确；安卓全套单测与 `assembleRegularRelease` 通过；`release_gate.py` / `check_five_channels.py` 全绿；本地副本已同步 1.4.12.7。
- 未完成/待办：GitHub 推送时出口 502（提交 `e3bb3e1`、tag、产物已在本地/Gitee 待补 GitHub Release）；商店 MSIX 1.4.1207.0 待账号本人上传；WinGet PR 待提；合同专用字段（统一社会信用代码等）未自动识别，见 docs/15 待办。
- 归档：本次 ZIP 已解压处理，按自动归档规则待发版完成后压缩归档。

## 2026-12-17 · 1.4.12.6：替换按钮无反馈 / 替换文字压缩 / 普通词误判姓名修复
- 做了什么：修复打码状态下点替换/占位符按钮无反馈与状态不一致、切换模式重置页码、替换只盖半截/压成单字宽且字号变小、路线/时间/平台词误判姓名、姓氏打码开关与设置入口同步；安卓端同步整词框/原字号绘制、冷启动账本与护栏。
- 改了哪些文件：`pdfmask.py`、`pdfmask_webui.py`、安卓 `Detector.kt` / `Tables.kt` / `Model.kt` / `MaskText.kt` / `AppPrefs.kt` / `AppViewModel.kt`、`NameScanTest.kt`、`ReplaceBookTest.kt`、`CHANGELOG.md`、`release/v1.4.12.6/RELEASE-NOTES.md`、`version_info.txt`、`build.gradle.kts`、`使用说明.txt`、站点与 WinGet/scoop 清单。
- 怎么验证的：桌面自检全过、姓名规则 52/52、误伤长文 0、两端规则文本一致；原始路线报告 0 误判；替换导出实测整词框 11.48pt 原字号、预览与导出一致；安卓单测与 `assembleRegularRelease` 通过；五渠道 `check_five_channels.py` 全绿、`release_gate.py` / `verify_site_links.py` 通过；GitHub/Gitee 四附件 + AppImage 全部上传，本地副本已同步 1.4.12.6。
- 本次未做，留待下次：占位符较长时仍按框宽等比缩小（不覆盖邻文）；商店 MSIX 1.4.1206.0 待账号本人上传 Partner Center；WinGet PR 待提。
- 归档：本次无外部 ZIP 包。

## 2026-12-17 · 1.4.12.5：Rev7 复核包维修 + 四种打码效果 + 英文识别 + 版权/反馈说明发版
- 做了什么：按 Rev7《000 必读》先 A 后 B：A 四种打码效果（像素/模糊/擦色/圆点，桌面+安卓全路径）；任务 19 更新说明图片/GIF（两端）+ 安卓安装提示可「不再提醒」。B 修 R-12.4-01「按月」误遮（虚词+名词 50 词两端同步）、R-12.4-02 安卓规则对齐（RE_EMAIL/RE_NAME_BIZ/RE_NAME_ROLE_AS/拉丁空格恢复/37 条 golden）、英文四表 + 姓名/电话/SSN/驾照/地址/分组卡；上两条（版权治理 + 识别不准反馈说明）随本版落地应用内与 WinGet 文案。
- 改了哪些文件：`pdfmask.py`、`pdfmask_update.py`、`pdfmask_webui.py`、安卓 `Detector/Tables/PdfTextExtractor/TextToken/PdfMasker/AppPrefs/AppViewModel/ReleaseDigest/AppInfoDialog/SettingsDialog/UpdateNotes/WorkScreen` + 新增 `MaskStyleDialog.kt`/`RemoteImage.kt`；`CHANGELOG.md`、`release/v1.4.12.5/RELEASE-NOTES.md`、`version_info.txt`、`build.gradle.kts`、`COPYRIGHT.md`、`CONTRIBUTING.md`、PR/Issue 模板、`docs/13`、新增 `docs/14-复核包v1.4.12.4处理记录.md`、站点与 WinGet/scoop 清单、`使用说明.txt`。
- 怎么验证的：姓名规则 52/52、误伤回归 0、端到端自检全过、两端规则文本一致、golden 37 条；安卓 release 单测 0 失败；exe 冒烟 HTTP 200（260 项命中、回读无残留）；AppImage WSL 构建 + 冒烟通过；`check_five_channels.py --tag v1.4.12.5` 五项全绿；`release_gate.py`、`test_release_digest.py`、`verify_site_links.py` 全过；GitHub/Gitee 四附件上传成功、Gitee latest=v1.4.12.5；副本仓库快进到 43aa6eb 并同步 exe/APK/MSIX。
- 本次未做，留待下次：英文跨行姓名与纯 OCR 英文扫描件精度、安卓竖排行矩形并集、机构名不自动识别（设计边界，已写明）；商店 MSIX 1.4.1205.0 待账号本人上传 Partner Center；R-12.1-02 OCR 并行仍挂账；Rev7 ZIP 已归档。
- 补记（同日 13:34）：发版后漏跑 `dev/sync_local_copy.py`，本机日常在用的 `C:/Users/YB/PDF隐私打码工具/PDF隐私打码工具.exe` 仍停在 1.4.12.3，经用户提醒已补到 1.4.12.5（旧版备份 `_old/PDF隐私打码工具-1.4.12.3.exe`、旧说明备份 `_old/使用说明-1.4.6.txt`，使用说明.txt 也同步到 v1.4.12.5）。**以后每次发版务必跑 `dev/sync_local_copy.py`（会读 dev/.local_copy_target），这一步和五渠道上传同等重要。**
- 归档完成（同日 13:40，用户「压缩包全部确认归档，以后不需要我再说了」）：`D:/_zip_work` 全部解压目录 + `_ocrfix`/`_ocrfix3` 残留已用 7z `-mx=9` 压成 6 个 ZIP 存 `D:/_zip_archive/`（原始 Rev2/Rev3/Rev7 ZIP 副本仍在），逐个 `7z t` 校验 OK 后删散文件；`_zip_work` 现为空。**归档规矩改为自动**：以后发版完当次就归档，不再等用户确认（已写 AGENTS.md 第15条 + MEMORY.md 第11条）。

## 2026-12-17 · 版权归属与贡献规则（已随 1.4.12.5 提交发版）
- 新增 `COPYRIGHT.md`：版权归项目所有者单独持有；默认 AGPL-3.0-or-later；保留未来商业双授权；外部 PR 只接受不转让版权的小补丁；提交即授予全球/永久/不可撤销/可再许可（含商用）授权；明确不构成共同版权人。
- 同步更新：`CONTRIBUTING.md` 第 5 节、`.github/PULL_REQUEST_TEMPLATE.md`（版权确认勾选，镜像 `.gitee/` 同款）、`.github/ISSUE_TEMPLATE/config.yml`、`ADDITIONAL-TERMS.md` 第六节+英文摘要、`NOTICE.md`、`README.md` 中英许可/文档表/反馈段、`DOCS.md` 索引、`docs/13` 待办。
- 本次未做，留待下次：五端应用内版权声明、源码版权头、`version_info.txt` 的 LegalCopyright —— 全部登记在 `docs/13`，不改 .py/.kt，不重打包，不发版。上一轮展示层反馈说明改动仍留在工作区未提交。
## 2026-12-17 · 识别不准反馈说明（已随 1.4.12.5 提交发版）
- 做了什么：官网首页新增「识别不准反馈」区块（中英双语 i18n + 重生成英文页），README 中英补同款说明与官网「主要功能一览」三卡文案，新增 Issue 模板 `recognition-feedback.yml`（三行必填：文档类型/出错现象/能否附脱敏样例），新增待办 `docs/13-识别不准反馈-五端补齐待办.md`。
- 说明口径：真实样本优于测试集/AI 样例；只描述问题也有用；可附对比截图或脱敏单页；禁未脱敏原件与整份文件；不出现真实姓名（某先生/某女士）；渠道 GitHub/Gitee Issues 选「识别不准反馈」；程序内无表单无上传，保持全程本地。
- 本次未做，留待下次：五端应用内补齐该说明与 Issue 链接（见 docs/13），本次未改程序、未重打包、未发版，等用户明确发版或修大 bug 时一并处理。
- 备注：本次为展示层改动，未提交、未升版本号。

## 2026-12-16 · 1.4.12.4：复核包 Rev3 中文端修复发版
- 做了什么：复核包 Rev3（第四批刁难报告 + 12.3 复核）12 条逐条复跑核实，全部成立并已修：①OCR 路径：近白噪点页不做对比度拉伸、最小行高按本页框中位封顶、表格竖线不算墨；②词表：单姓 349 / 复姓 64（均含繁体）、名用字补常用与繁体；③规则：连续姓名串、间隔号/空格/少数民族名、竖排旋转按字符框并集、月级出生日期、跨行邮箱、文字层不做字距纠偏、命中占位防半截重复；④误伤：停用词补 21 个常用词；⑤抹除：文字删除框收缩到不碰邻行字符（页眉不再删标题）。
- 改了哪些文件：`pdfmask.py`、`pdfmask_ocr.py`、安卓 `Detector.kt` / `Tables.kt`、`CHANGELOG.md`、`release/v1.4.12.4/RELEASE-NOTES.md`、`version_info.txt`、`android/app/build.gradle.kts`、`docs/08`、新增 `docs/12-复核包v1.4.12.3处理记录.md`、站点与 WinGet/scoop 清单。
- 怎么验证的：15 份样本复跑（T1–T9 全中、I1/I2/I3 全中、S1/S3 全中，S2 姓名 8 为 OCR 认错字）；姓名规则 52/52、两端规则文本一致、桌面自检全过；安卓 debug 167 / release 165 单测 0 失败 + assembleRegularRelease 成功；`check_five_channels.py --tag v1.4.12.4` 五项全绿；`release_gate.py` / `test_release_digest.py` 通过。
- 本次未做，留待下次：英文姓名与英文格式规则（1.4.13.0）；S2 低质扫描的 OCR 错字属模型精度；R-12.1-02 行距极紧 OCR 并行仍挂账；商店 MSIX 1.4.1204.0 仍待账号本人上传 Partner Center。
- 备注：Rev3 ZIP 副本已在 `D://_zip_archive//`，解压目录 `D://_zip_work//Rev3_20261216//`，等用户确认后再压缩归档并删散文件。

## 2026-12-15 深夜 · 核查微软商店版是否最新（只读核查，未改未提交）
- 做了什么：用户质疑「商店版能否下到最新」。查三份独立证据：① 微软官方目录 API `displaycatalog.mp.microsoft.com/v7.0/products?bigIds=9MZ3NMPZW0WB` 返回 `Version=281492228997120` 解码为 `1.4.1105.0`、`PackageFullName=2A1119AD.PDFPrivacyMasker_1.4.1105.0_x64__jbdmqey3c3vrj`；② 商店页 `apps.microsoft.com/detail/9MZ3NMPZW0WB` HTTP 200、标题/描述真实存在（说明已上架，docs/08 里「尚未提交」是 12-11 旧记录）；③ 本地产物已到 `dist/msix/PDFPrivacyMasker_1.4.1203.0_x64.msix`，GitHub v1.4.12.3 Release 也含该 MSIX 附件。
- 结论：商店实际上架版本仍是 `1.4.1105.0`（产品 1.4.11.5，12-11 上架），比项目最新 1.4.12.3 落后 4 个小版本；1.4.12.2/1.4.12.3 的 MSIX 只进了本地与 GitHub Release，**从未提交到 Partner Center**。五渠道检查里的「MSIX ✓」只代表本地产物就绪，不代表商店已更新。
- 本次未做，留待下次：让商店用户下到最新，必须账号本人在 Partner Center 草稿 Submission 1 上传 `1.4.1203.0` 包并提交认证，Agent 无账号无法代做；程序内「检查更新」跳 GitHub 下载 exe 与商店托管更新冲突， docs/08 §6 仍挂账。

## 2026-12-15 · 1.4.12.3：复核包 Rev2 中文端修复发版
- 做了什么：按复核包 Rev2 逐条修中文端识别：文字层姓名框不再吞后文、去掉号码/姓名冗余扩边、邮箱加边界与 TLD 白名单、地址前缀循环剥离与文字层跨行承接、17/18 位整串优先与残段合并修复、补虚词/角色词/岗位词与名用字、表头列跳过含冒号字段行、出生日期支持 M/D/YYYY。英文端按用户要求留待单独处理。
- 改了哪些文件：`pdfmask.py`、安卓 `Tables.kt`、`CHANGELOG.md`、`release/v1.4.12.3/RELEASE-NOTES.md`、`version_info.txt`、`android/app/build.gradle.kts`、站点与 WinGet/scoop 清单、`dev/publish_github_release.py` 与 `dev/sync_gitee_releases.py`（补 `.msix` 上传）、`AGENTS.md`（收尾话术精简为「隐私核对已过 / 五端自检发布已过 / ZIP 已解压归档」）。
- 怎么验证的：姓名规则 52/52、误伤 0、两端规则文本一致、桌面自检全过、安卓单测通过；复核包中文样本 99/101（余 2 项为英文姓名）；`check_five_channels.py` 五项全绿；`release_gate.py` / `verify_site_links.py` / `test_release_digest.py` 全过；两端 Release 四件附件核对一致。
- 本次未做，留待下次：英文姓名与英文格式规则（属 1.4.13.0 功能级）；R-12.1-02 行距极紧 OCR 并行问题。
- 附带修复：迁盘后 M 盘「PDF隐私打码工具-开源包」junction 指向已失效的 C 盘旧路径，已重建 `C://Users//YB//PDF隐私打码工具-开源包` → `D://PDF隐私打码工具-开源包` 并镜像同步。


## 2026-12-14 · 1.4.12.2：逐条核实外部复核包（v1.4.12.1）并修复
- 做了什么：复核包 4 条逐条本机复现。修 3 条：①「申请人于 2026 年」的介词「于」被补遮（1.4.12.1 新引入的误伤）；②律师函落款裸「X 律师」认不出（OCR 把「王」读成「年」）；③长号码碎片单独成伪条目（`idcard 743` 一类）。第 4 条（灰块竖跨两行）查明是 OCR 行合并，未改，列为已知边界。
- 改了哪些文件：`pdfmask.py`（`_STUB_NOT_NAME` + 年份闸、`RE_NAME_LAWYER_BARE`、`SURNAME_OCR_FIX` 补「年」、长串碎片合并）、安卓 `Tables.kt` / `Detector.kt`、`dev/test_name_rules.py`（44→52 项）、`docs/08`、`docs/03`、新增 `docs/11-复核包v1.4.12.1处理记录.md`。
- 怎么验证的：合集图片版逐条 diff 基线（消失的全是误判/碎片，新增的是真名与整串，覆盖只增不减）；姓名回归 52/52；两端规则文本一致；安卓 165 项单测 0 失败。
- 本次未做，留待下次：R-12.1-02（行距极紧时 OCR 并两行 → 灰块竖跨两行），需在 `pdfmask_ocr.py` 的行切分层做，风险单独评估。
- 复核包其余说法（商店按钮失效、自动开浏览器、更新无闭环、WinGet 落后）经核实**均已被 1.4.12.1 修掉**，复核包读的是更早的代码。

## 2026-12-13 晚段 · 1.4.12.1：五渠道补齐（替换范围询问 + WinGet）
- 做了什么：安卓补「首次替换范围询问（全部/本页/只这一个）」，桌面与安卓都加「是否记住本次选择」；WinGet 四个清单从 1.4.11.10 纳入每版同步；修正 `version_info.txt` 的 `prodvers` 落后。
- 改了哪些文件：`pdfmask.py` / `pdfmask_webui.py` / `version_info.txt`、安卓 `AppViewModel.kt` / `ReplaceDialog.kt` / `build.gradle.kts`、`dev/stamp_assets.py` / `dev/selfcheck.py` / `dev/publish_all.py` / `dev/test_site_version.py`、新增 `dev/check_five_channels.py`、`AGENTS.md`、`docs/05-构建与发布.md`、`CHANGELOG.md`、`release/v1.4.12.1/RELEASE-NOTES.md`、站点与 scoop/WinGet 清单。
- 怎么验证的：桌面自检全绿；摘要回归 30/30；姓名规则 44/44；安卓单测与 `assembleRegularRelease` 通过；`dev/check_five_channels.py` 五项全绿（MSIX 内外 exe 哈希一致）；实测 `remember=false` 下次仍问、`remember=true` 不再问。
- 本次未做，留待下次：WinGet 的 PR 仍需按 1.4.12.1 重提或到旧 PR 催审（微软志愿者审核，无法代做）。
- 长期规则：**五个渠道 = Windows exe + 商店 MSIX + Linux AppImage + 安卓 APK + WinGet 清单**，已写进 `AGENTS.md` 第 3 节顶部与 `docs/05` 5.2；判据是 `python dev/check_five_channels.py`。

