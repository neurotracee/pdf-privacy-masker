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

## 2026-12-20 · 1.4.12.15：Rev9 英文深度复核 + 第四轮 English 专项合并修复
- 做了什么：OCR `_latin_respace` 还原英文词间空格+词表；英文姓名全大写/称谓/倒序/重音/跨行/中英角色；合同短语降噪；测试卡去低熵+Amex 4-6-5；护照/MRZ/免费与国际号码/空格SSN；多国地址与标签整段/跨行；内嵌图按默认与1.8倍双识别择优；安卓 Tables/Detector 同步 + NameScanTest 补4项。
- 改了哪些文件：pdfmask.py、pdfmask_ocr.py、android Detector/Tables/NameScanTest、dev/test_name_rules.py、CHANGELOG、release/v1.4.12.15、docs/20、version_info.txt、build.gradle.kts、站点与清单；版本号 1.4.12.15（多枚 P0 按规则进两位）。
- 怎么验证的：test_name_rules 140/140、无隐私/误报 0、addr_wrap 12/12、parity、digest；selfcheck 全过；安卓单测 NameScan 24 项全过；英文专项 144/147（98.0%，文字层13份全中）；Rev9 文字层11/11、图片层6组与R20正常；release_gate/五渠道。
- 本次未做，留待下次：强透视/大角度斜拍、双栏列切分、手写批注、低置信度提示界面；E13/E20 物理残损/重叠字无法还原。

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

