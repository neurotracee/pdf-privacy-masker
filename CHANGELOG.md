# 1.4.13.4（2026-12-30）

**中文** | [English](#14134)

更新级别：建议（跳过逻辑、底栏图标、全屏配色与更多菜单四项统一修整）

> **一句话**：新手教程「跳过本步」只跳过当前这一步；底栏按钮还原手掌、虚线框、斜橡皮与弧形撤回图标；全屏改柔和深灰蓝配色；更多菜单精简为四项。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 跳过只跳过当前这一步（Windows + 安卓）

- 新手教程右上按钮改为「跳过本步」：点击后只跳过正在学的这一步并进入下一步，教程继续保留，也不再提前写入「已完成教程」标记。
- 只有亲手做完所有步骤，或在最后一步点「结束教程」，才算真正结束新手教程。安卓与桌面五包行为一致。

## 2. 底部工具坞五个按钮按原型还原（Windows + 安卓）

- 底栏依次是「查看（蓝色手掌）」「框选（虚线方框）」「橡皮（斜放橡皮擦）」加分隔线，再接两个弧形箭头的撤回与恢复按钮，不再用直箭头或变形的勾子图标。
- 安卓端修好了手掌与橡皮矢量图标志位挤在一起被错误读成一个数字的问题，手掌和橡皮擦轮廓现在完整清晰；桌面端同步替换为同一套原型图标，文字统一叫「查看」。

## 3. 全屏查看页改用折中配色（Windows + 安卓）

- 画布底色从近纯黑改为柔和深灰蓝，顶栏与底栏用稍深的同色阶，底部工具坞、缩放胶囊和页码胶囊统一为同一深灰蓝卡片色，选中态用蓝色高亮。
- 不再出现纯黑背景配刺眼纯白控制台和纯白缩放条的强反差，电脑与手机观感一致。

## 4. 更多菜单精简，其余功能收进设置（Windows + 安卓）

- 「更多」菜单按原型改为卡片式四项：查看效果、手写体增强（带「实验」标）、新手教程与手势，以及红色警示的重置到初始状态（副标题标明清除手动框与擦除、恢复全选）。
- 更多菜单里不再放全屏查看和按页导出两个重复入口（页面上原有的全屏图标与顶栏「按页导出」按钮照常保留），也不再平铺设置与关于。
- 安卓端把「打开示例 PDF」收进设置弹窗，设置弹窗原本就有新手教程、运行日志与关于入口，并在工作台顶栏右侧新增齿轮图标，一步直达设置；电脑端同样把示例、重选文件与教程收进设置弹窗，右上角原有的设置与关于入口保留。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.13.4.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1304.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.13.4-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.13.4-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.13.4-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.13.4-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="14134"></a>
# Release Notes

Update level: recommended (four unified polish items across tutorial, dock, full screen and More menu)

> **In one line**: Skip only skips the current tutorial step, dock icons match the prototype, full screen uses soft slate colors, and More is trimmed to 4 items.

> Before installing, see [Before you install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md) for Android unverified-developer / third-party-data prompts, Windows SmartScreen, and the app's only network behavior.

## 1. Skip only skips the current step (Windows + Android)

- The tutorial button now says Skip step and moves to the next step only, without closing the whole tutorial or marking the tutorial as done early. Only finishing every step or pressing Finish tutorial on the last step marks it complete.

## 2. Bottom dock buttons restored to the prototype (Windows + Android)

- The dock shows the blue hand for View, dashed box for Box, tilted eraser for Erase, a divider, and two curved undo/redo arrows. On Android the packed SVG arc flags that mangled the hand and eraser are fixed; desktop uses the exact same icon paths.

## 3. Softer slate palette in full-screen view (Windows + Android)

- The stage changes from near-black to a muted slate blue, bars use a slightly darker slate, and the dock, zoom pill and page pill share one matching dark-slate surface instead of stark white on pitch black.

## 4. Streamlined More menu with extras in Settings (Windows + Android)

- More now holds four card-style rows: Preview result, Handwriting (with a Beta tag), Gesture tutorial, and a red Reset to initial row. Duplicate Full screen and Export pages rows are removed from More while their original page buttons remain.
- Open sample PDF moves into Settings on Android, which already contains tutorial, logs and About, and a gear icon is added to the workbench top bar so Settings stays one tap away. Desktop likewise moves sample and re-pick-file actions into its Settings dialog.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.13.4.exe`
- Windows store package: `PDFPrivacyMasker_1.4.1304.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.13.4-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.13.4-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.13.4-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.13.4-macos-x64.zip`
# 1.4.13.3（2026-12-29）

**中文** | [English](#14133)

更新级别：建议（教程改为蓝框 + 手形圈出具体控件，并纠正「双击方框」文案）

> **一句话**：新手教程第 5～8 步不再让你自己找按钮：蓝白呼吸框 + 轻摆手形直接圈出当下要点的那一处（纸面方框 / 效果胶囊 / 目标圆标 / 翻页右箭头），照着点完才进下一步；同时把「轻点方框」全面改成真实规则「双击方框 = 取消或恢复打码」，并修掉当前效果本来就是模糊时会卡住的问题。六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 第 5～8 步改为蓝框 + 手形手把手引导（六端统一）

- **上手 1（双击方框）**：自动载入两页虚构示例 PDF 后，直接在纸面上圈出第一处方框并伸出手形；照蓝框**双击这一处**（或点侧边/下方列表里对应那行的复选框）才算完成，未完成前「下一步」锁定。
- **上手 2（换打码效果）**：分两下带着走——先圈出效果胶囊，点开后蓝框自动挪到效果条里的目标圆标，点中才算完成，并自动收起效果条。
- **上手 3（翻到第 2 页）**：圈住底部翻页条的「›」右箭头，点它翻页才算完成。
- 引导层只负责画框、气泡文字与手形，不挡任何点击；蓝框带白色描边，圈在深色效果条上也能看清。桌面端（Windows 便携 exe、微软商店 MSIX、macOS 两个包、Linux AppImage）与安卓端共用同一套规则。

## 2. 「轻点方框」统一纠正为「双击方框」

- 正式文档纸面方框的真实规则是：**双击 = 取消这处打码，再双击 = 恢复**；侧边列表的复选框才是单击。教程标题、说明文字、手势 1 练习区全部按此纠正，安卓端练习区也从单击改为双击，不再误导。

## 3. 修掉会卡住的一处逻辑

- 原第 6 步固定要求点「模糊」圆标；如果当前打码效果本来就是模糊，再点同一个状态不会变化，会永远过不了。现在按当前效果自动挑一个不同的目标圆标（例如当前是模糊就改圈「圆点」），文案同步变化。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.13.3.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1303.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.13.3-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.13.3-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.13.3-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.13.3-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="14133"></a>
# Release Notes

Update level: recommended (tutorial now spotlights the exact control to act on, and fixes the "tap a box" wording)

> **In one line**: Steps 5–8 of the tutorial no longer ask you to hunt for buttons on your own: a pulsing blue ring plus a small waving hand spotlight the exact target (page box / style pill / target effect circle / next-page arrow), and you only advance by doing that action. The misleading "tap a box" wording is corrected everywhere to the real rule "double-click a box = unmask / re-mask", and a stuck-step bug when the current mask style is already Blur is fixed. Released across all six packages.

> Before installing, see [Before you install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md) for Android unverified-developer / third-party-data prompts, Windows SmartScreen, and the app's only network behavior.

## 1. Steps 5–8 now guide you with a spotlight ring + hand (same rules on all six builds)

- **Practice 1 (double-click the box)**: after loading the two-page fictional sample PDF, the app rings the first box on the page and shows a hand. Double-click that circled box (or tick the matching row in the side/bottom list) to finish; Next stays locked until you do.
- **Practice 2 (mask style)**: two guided clicks — first the circled style pill; once the effect bar opens, the ring moves onto the target circle in it. Picking it finishes the step and closes the bar.
- **Practice 3 (go to page 2)**: the › next arrow in the bottom page bar is circled; clicking it turns the page and finishes the step.
- The guide layer only paints the ring, a small label and the hand; it never blocks clicks. The ring has a white outline so it stays visible on the dark effect bar. Desktop (Windows portable exe, Microsoft Store MSIX, both macOS zips, Linux AppImage) and Android share the same rules.

## 2. "Tap a box" corrected to "Double-click a box"

- On the real page, **double-clicking a box removes that mask, and double-clicking again restores it**; list checkboxes are single-click. Tutorial titles, descriptions and the Gesture 1 practice pad now match this, and the Android practice pad was changed from single-tap to double-tap too.

## 3. Fixed a step that could get stuck

- Step 6 used to require clicking the "Blur" circle; if the current mask style was already Blur, clicking it changed nothing and the step could never pass. The target circle is now chosen from the current style (e.g. when it is already Blur, "Dots" is circled instead) and the wording follows.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.13.3.exe`
- Windows Store package: `PDFPrivacyMasker_1.4.1303.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.13.3-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.13.3-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.13.3-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.13.3-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (plus `SHA256SUMS-linux.txt` for Linux)

---

# 1.4.13.2（2026-12-29）

**中文** | [English](#14132)

更新级别：建议（新增带手形演示的全端新手引导与两页示例 PDF）

> **一句话**：新增「新手教程与手势」分步跟做引导：用手形动画演示轻点、双指缩放与拖动框选，再用内置的两页虚构示例 PDF（绝无真实隐私信息）带你亲手练一遍。首次安装自动弹一次，看完或跳过、以后更新应用都不会再自动弹出；想学随时可从「设置」「更多」或「关于」里点开。六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 带手形演示的分步教程（用户亲自动手跟做才进下一步）

- **第 1～4 步（安全练习区 + 手形动画）**：真实画出食指手势，演示「点一下」、双指捏合缩放、按住拖动框选，配有点击涟漪、双指张合与拖动虚线轨迹动画；配「跳过」「上一步」和「下一步」，前 7 步必须亲手完成当前动作，「下一步」才会点亮并在约 1 秒后自动推进（手动点任意按钮随时取消自动跳转）。
- **第 5～7 步（在两页示例 PDF 上实战）**：自动载入内置的两页示例 PDF（身份证、手机号、银行卡、姓名、地址、邮箱等全部为合法校验位生成的**纯虚构数据**，页面显著位置标注「虚构数据」），手把手教你：在页面点方框勾选、换打码效果（像素/模糊/擦色/圆点圆标条）、翻到第 2 页。教练卡片按步骤自动停靠在空白边距或紧凑顶部，不遮挡效果胶囊、圆标条和翻页按钮。
- **第 8 步总结**：交代双击方框取消/恢复打码、右上四角括号进新版全屏、导出打码 PDF 不改原件。

## 2. 只在首次安装弹一次，重看入口常驻

- 引导完成标记 `tutorialDone` 存在本地设置里、**不绑定版本号**：首次安装没看完也没跳过时自动弹出一次；点「完成引导」或「跳过」都会立即记为已完成，刷新/重启软件、**以后升级新版本都不会再自动弹**。
- 想再看或再练，随时可走三个常驻入口：首页的「新手引导（手形演示）」与「打开两页示例 PDF」按钮、工作台「更多 ▾」菜单的「新手教程与手势 / 打开示例 PDF」、「关于」弹窗里的对应按钮；安卓端另在「设置」列表新增「新手教程与手势（带手形演示）」一行。
- 卡片外的区域触摸/鼠标可穿透到真实工作台，支持中途随手操作；练习全程在本机离线完成。

## 3. 打包与同步说明

- 两页示例 PDF（`assets/tutorial_sample.pdf`，约 15 KB）已打入 Windows 便携 exe、微软商店 MSIX、Linux AppImage、macOS 便携包（Apple Silicon / Intel）和 Android APK（APK 内置 assets，不联网下载）。
- Linux AppImage 继续只由 GitHub CI（ubuntu-22.04）从 tag 干净源码构建；Gitee 附件策略优化为「只完整保留最新一版六包」，配合 1 GB 附件配额自动清理与 3 线程并发上传，避免旧版附件占满配额导致新版只传上去一部分或卡住。
- Windows 便携 exe、微软商店 MSIX（1.4.1302.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.13.2。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.13.2.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1302.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.13.2-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.13.2-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.13.2-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.13.2-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="14132"></a>
# Release Notes

Update level: recommended (adds hand-animated, follow-along gesture tutorial and a two-page sample PDF on all platforms)

> **In one line**: Adds a step-by-step "Gesture tutorial" with animated hand illustrations for tap, pinch-to-zoom and drag-to-box, plus a built-in two-page **fictional** sample PDF (zero real personal data) for hands-on practice. It auto-shows once after first install; after finishing or skipping it never auto-pops again on app updates, and stays replayable from Settings, More and About. Released across all six packages.

> Before installing, see [Before you install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md) for Android unverified-developer / third-party-data prompts, Windows SmartScreen, and the app's only network behavior.

## 1. Hand-animated, action-verified tutorial

- **Steps 1–4 (sandbox pad + hand animation)**: drawn index-finger hand graphics with tap ripples, two-hand pinch and dashed drag trails demonstrate tap selection, pinch zoom and drag-to-box. Each step offers Skip, Back and Next; for the first 7 steps Next stays disabled until you actually perform the gesture, then lights up and auto-advances after ~1s (cancelled if you click manually).
- **Steps 5–7 (hands-on on the 2-page sample PDF)**: loads the bundled two-page PDF generated with check-digit-valid but **entirely fictional** ID, phone, bank card, name, address and email values, clearly watermarked as fictional. You learn by doing: tapping boxes to toggle selection, switching mask styles via the effect bar, and flipping to page 2. The coach card docks out of the way of style pills, the inline circle bar and the page turner.
- **Step 8 (wrap-up)**: double-tap to unmask/re-mask, top-right expand button for the new fullscreen view, and exporting without touching the original file.

## 2. First-install once, replay anytime

- The `tutorialDone` flag is stored in local settings independent of app version: it auto-shows on first install, and marking it done via Finish or Skip (persisted locally) guarantees it will not auto-pop on restart or future updates.
- Persistent replay entries: Home page buttons ("Gesture tutorial" / "Open sample PDF"), Workbench More menu, the About dialog, and a dedicated "Gesture tutorial & gestures" row in Android Settings.
- Touches outside the coach card pass through to the real workbench; everything runs locally offline.

## 3. Packaging & release hygiene

- The bundled sample PDF (`assets/tutorial_sample.pdf`, ~15 KB) is packaged into Windows exe, Store MSIX, Linux AppImage, both macOS zips and Android APK (built-in assets, no network fetch).
- Linux AppImage is built solely by GitHub CI on Ubuntu 22.04 from the clean tag; Gitee sync now keeps full 6-package attachments for the latest release only (within Gitee's 1 GB cap), auto-pruning old assets and uploading with 3 parallel threads to prevent partial uploads.
- Windows portable exe, Microsoft Store MSIX (1.4.1302.0), Linux AppImage, Android APK, WinGet manifests and macOS packages are all aligned at 1.4.13.2.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.13.2.exe`
- Windows Store package: `PDFPrivacyMasker_1.4.1302.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.13.2-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.13.2-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.13.2-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.13.2-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (plus `SHA256SUMS-linux.txt` for Linux)


# 1.4.13.1（2026-12-29）

**中文** | [English](#14131)

更新级别：建议（按定稿还原控制台细节，电脑端与安卓端规则统一）

> **一句话**：按两份定稿草稿逐项还原工作台细节：修复更新弹窗下边框缺失与正文挤压，统一「本页进度（第 X 页）/ 总进度」，还原选择/框选/橡皮与撤销工具坞、四胶囊小箭头、新版全屏界面与深底浅点圆点效果及内嵌圆标效果条；多份 PDF 来回切换不再重新识别。六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 更新弹窗、工具坞、全屏与多 PDF

- 更新弹窗四边框完整、底部冗余区压缩，说明框四边完整内滚，正文占比提高；安卓四胶囊小 V 放大居中、按钮不折行。
- 进度统一为「本页进度（第 X 页）」与「总进度」，扫描子集显示原 PDF 真实页号，批量总进度按份数折算。
- 还原选择/框选/橡皮工具坞与撤销/恢复、新版深底三段式全屏、深底浅点圆点效果与内嵌圆标效果条；预览细描边不盖色块。
- 多份 PDF 切换走文档会话缓存，不重新上传或重新识别，勾选/页码/历史/橡皮全部保留。
- Linux AppImage 正式包统一只由 GitHub CI 在固定 Ubuntu 22.04 环境按 tag 干净源码构建（本地子系统仅作调试），安装包与 SHA256SUMS-linux.txt 同批更新，保证各下载渠道拿到同一份文件。

## 2. 六端同步

- Windows 便携 exe、微软商店 MSIX（1.4.1301.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.13.1。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.13.1.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1301.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.13.1-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.13.1-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.13.1-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.13.1-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="14131"></a>
# Release Notes

Update level: recommended (finalize workbench details per the design spec, unified across desktop and Android)

> **In one line**: Restores the workbench details from the finalized drafts: fixes the missing bottom border and cramped body of the update dialog, unifies "Current page (page X) / Overall" progress labels, restores the Select/Box/Eraser dock with undo/redo, chip icons and enlarged chevrons, the new fullscreen view, the dark-background light-dot mask and inline effect bar, and stops re-scanning when switching between multiple PDFs. Shipped across all six platforms.

> Before installing, see [Before you install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md) for why Android warns about an unverified developer or third-party data collection, why Windows shows a SmartScreen warning, and the app's only network behavior.

## 1. Update dialog, dock, fullscreen and multi-PDF

- Full four-sided borders on the update dialog and framed notes body with compact footer; unified enlarged chevrons on Android chips and single-line buttons.
- Progress unified as "Current page (page X)" and "Overall" with real PDF page numbers and batch-weighted overall percentage.
- Restored Select/Box/Eraser dock with undo/redo, new dark three-part fullscreen, dark-ground light-dot mask and inline effect bar.
- Per-document session cache keeps selection, page, history and erasers when switching imported PDFs without re-scanning.

## 2. Six-platform parity

- Windows portable exe, Microsoft Store MSIX (1.4.1301.0), Linux AppImage, Android APK, WinGet manifests and macOS portable packages are all aligned at 1.4.13.1.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.13.1.exe`
- Windows Store package: `PDFPrivacyMasker_1.4.1301.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.13.1-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.13.1-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.13.1-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.13.1-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (plus `SHA256SUMS-linux.txt` for Linux)

---

# 1.4.13.0（2026-12-28）

**中文** | [English](#14130)

更新级别：建议（电脑端与安卓端控制台界面重做）

> **一句话**：按定稿草稿重做电脑端和安卓端工作台控制台：界面更清爽、信息分层更明确，常用操作一屏可达，次要功能收进侧栏页签和「更多」面板。六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)。

## 1. 电脑端控制台重做

- 顶部改为简洁文档栏：品牌、扫描件标签、本机运行状态、设置/关于/退出，去掉原来堆在一起的提示文字。
- 左侧栏改为「结果 / 白名单 / 替换」三个页签，识别结果支持搜索；分类筛选与全选/全不选集中在一处，条目按「原文摘要 + 分类 + 页码」显示。
- 预览区新增顶部悬浮药丸工具（打码效果、姓名范围、缩放、提示、全屏）；底部悬浮工具坞集中翻页、查看/框选/橡皮、撤销/恢复和预览开关。
- 底部操作栏精简为「按页导出 / 更多 / 生成打码 PDF」，重置、重新选择文件、手写增强收进「更多」菜单；拖入首页、弹窗和按钮统一视觉风格。

## 2. 安卓端控制台重做

- 顶栏改为文档栏：返回、文件名与扫描件标签、识别统计、按页导出和更多按钮；全局品牌栏不再占用工作台高度。
- 设置与会话操作改为可横向滑动的胶囊按钮：打码效果、姓名打码范围、白名单、替换；待确认提醒收成一条紧凑提示。
- 预览区只保留 OCR 标识和全屏按钮，底部改为悬浮工具坞（查看/框选/橡皮/撤销/恢复）；翻页、识别结果折叠条、主操作条各自独立一行。
- 「更多」改为底部面板，集中手写增强、查看效果、全屏、重置、按页导出、设置与关于；弹出面板统一为圆角卡片。

## 3. 说明：六端同步

- Windows 便携 exe、微软商店 MSIX（1.4.1300.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.13.0。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.13.0.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1300.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.13.0-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.13.0-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.13.0-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.13.0-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="14130"></a>
# Release Notes

Update level: recommended (desktop and Android workbench console redesign)

> **In one line**: The desktop and Android workbench consoles are rebuilt from the finalized design draft: a cleaner layout, clearer hierarchy and one-screen access to common actions. Shipped across all six platforms.

## 1. Desktop console redesign

- A simpler document bar at the top: brand, scanned tag, local status and Settings/About/Quit.
- Results / White list / Replace tabs with searchable results, category filters and select-all/none together; each row shows value summary, category and page badge.
- Floating pills for mask style, surname scope, zoom, help and full screen; a floating dock for paging, View/Box/Eraser, undo/redo and preview.
- Bottom bar trimmed to Export pages / More / Generate masked PDF; reset, choose another file and handwriting live in More; drop screen, dialogs and buttons share one style.

## 2. Android console redesign

- Document top bar with back, file name and scanned tag, counts, Export and More; the global brand bar no longer takes workbench height.
- Scrollable chips for mask style, surname scope, white list and replacement; pending items collapse into one compact strip.
- Preview keeps only OCR label and full-screen button, with a bottom dock for View/Box/Eraser/Undo/Redo; paging, findings strip and primary action each get a row.
- More becomes a bottom sheet for handwriting, preview result, full screen, reset, export pages, settings and about; overlays use rounded cards.

## 3. Six-platform parity

- Windows portable exe, Microsoft Store MSIX (1.4.1300.0), Linux AppImage, Android APK, WinGet manifests and macOS portable packages are all aligned at 1.4.13.0.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.13.0.exe`
- Windows Store package: `PDFPrivacyMasker_1.4.1300.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.13.0-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.13.0-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.13.0-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.13.0-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (plus `SHA256SUMS-linux.txt` for Linux)

---

# 1.4.12.24（2026-12-26）

**中文** | [English](#141224)

更新级别：建议（扫描件与中英双语表单姓名/地址/证件识别修复、更新弹窗平台标签细分）

> **一句话**：修复第七批反馈中扫描件、斜向水印干扰与中英双语表单里姓名、地址、身份证号及银行卡/账号识别的漏遮与误遮；更新弹窗的更新条目平台标签细分 macOS / Linux / 桌面端，不再把「桌面端」笼统归为 Windows；安装包清单章节不再混进更新说明。六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 姓名识别更准确（全端）

- 斜向（约 20°～70°）水印或斜排文字不再与水平文字拼成同一行，减少由斜向水印引起的假表头、假字段与误遮。
- 支持「姓名 / Name：」等标签后接英文译名再接中文名的双语标签写法；姓名标签与角色词前排除「被」「向」等前缀字，避免把「向申请」「被委托人」一类普通搭配误当姓名。
- 修复短编号标题行下一行接「代为 / 代理 / 办理」等动词时被误拼成人名；修复名字末字为「和 / 与 / 及」且后接标点或行尾时被误截掉末字。
- 紧急联系人等标签独占一行、下一行写「中文名 / 拼音大写」时支持配对识别；补充护照号码、法定代表人等标签词，扩充文档通用英文词表，降低英文地名/机构词被当英文姓名误遮的概率。
- 纯英文短名的自动扩散增加词边界与最短长度限制，不再把嵌在更长英文词里的片段误扩散成姓名。

## 2. 身份证号与银行卡/账号识别（全端）

- 对 18 位、出生日期结构合理但省份码或末位校验位特殊的证件号增加结构兜底认领；支持 17 位数字加末位 X 的结构识别。标签后紧贴英文字母的编号（如字母开头的学籍编号）不按身份证处理。
- 证件号、银行卡/账号标签支持「标签 / 英文标签：」双语写法；账号标签后数字右侧边界不再误吞末位 X。
- 银行卡/账号 Luhn 校验命中但符合 18 位身份证出生日期结构时优先按身份证处理，避免 18 位身份证被改判成银行卡或截成 17 位卡号。
- 扫描件 OCR 少读出末尾一两位时，标签兜底灰块按字宽向右补齐，减少证件末位露出框外。
- 手机号旁因 OCR 重字粘出的残余数字只向右扩展遮盖框，不改写识别文本，避免结果清单里出现拼接后的长串数字。

## 3. 地址识别与误伤收口（全端）

- 地址标签补充户口地址、户籍地址、家庭住址、通讯/邮寄/办公地址等，并支持「地址 / Address」双语标签写法；裸「号」字提示改为「数字+号」，避免把「账号」「编号」当门牌地址。
- 地址值开头的「姓名,」前缀自动剥离；中文地址后接 ` / ` 英文地址时在斜杠前截断，中文地址不再拖入后面的英文地址段。
- 地址跨行续接遇到下一行是「出生日期」等新标签开头时不再续接；切剩的纯标签碎片（如只剩标签本身）不再作为地址打码。
- 表头/列区间识别跳过带冒号的声明句、英文表头译名重复项与后面紧跟字段值的普通表单行，减少把整段正文误判成跨页宽列而大面积误遮。

## 4. 更新弹窗与更新说明展示（Windows / Linux / macOS + 安卓）

- 更新说明条目的平台标签细分 Windows、macOS、Linux 与「桌面端」，「桌面端」不再笼统显示为 Windows；标题写「内核升级」等真实变更的章节正常保留，「安装包与校验」清单章节不再混进更新条目。

## 5. 说明：六端同步

- Windows 便携 exe、微软商店 MSIX（1.4.1224.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.12.24。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.12.24.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1224.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.12.24-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.12.24-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.12.24-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.12.24-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="141224"></a>
# Release Notes

Update level: recommended (batch-7 scan & bilingual form name/address/ID fixes, finer platform tags in update dialog)

> **In one line**: Fixes missed masks and false positives on scanned documents, slanted watermark interference and bilingual forms for names, addresses, ID numbers and bank card/account numbers reported in batch 7; update notes now tag macOS, Linux and generic desktop items distinctly instead of lumping desktop under Windows; installer checksum sections are excluded from update notes. Shipped across all six platforms.

> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md).

## 1. More accurate name detection (all platforms)

- Slanted watermarks and text (roughly 20°–70°) are no longer merged into horizontal visual lines, preventing slanted watermark text from forming false table headers, false fields and stray masks.
- Supports bilingual labels such as "姓名 / Name: …" and excludes prefix characters such as passive/request prepositions before name labels and role words so ordinary phrases are not mistaken for names.
- Fixed short numbered heading lines followed by "acted on behalf of / handles …" lines being joined into a name, and given names ending in conjunction characters ("和 / 与 / 及") losing their last character at punctuation or end of line.
- Supports emergency-contact labels on their own line followed by "Chinese name / uppercase romanization" on the next line; adds label terms such as passport number and legal representative, and expands the document English vocabulary to reduce place/organization words being masked as English names.
- Automatic propagation of short pure-ASCII names now enforces word boundaries and a minimum length so fragments inside longer English words are no longer propagated.

## 2. ID numbers and bank card/account numbers (all platforms)

- Adds structural fallback for 18-character IDs whose birth date is plausible but province code or checksum digit is non-standard, plus 17 digits followed by X. Alphanumeric identifiers immediately preceded by a letter (such as school student IDs starting with a letter) are not claimed as ID cards.
- ID and bank/account labels support bilingual "Label / English Label:" forms; the right boundary of account values no longer swallows a trailing X.
- When a 16–19 digit run passes Luhn but matches the 18-character ID birth-date structure, ID-card handling takes precedence so an ID is not misclassified as a bank card or truncated to 17 digits.
- When scan OCR drops the last one or two digits, the label-fallback mask box extends rightward by character width to cover the missing tail.
- Duplicate digit residue stuck next to a phone number only widens the mask rectangle without rewriting the detected text, avoiding concatenated long strings in the result list.

## 3. Address detection and false-positive cleanup (all platforms)

- Adds household/residential/mailing/office address labels and bilingual "Label / Address" forms; bare "号" address hints now require digits before 号 so words like account/serial number are not treated as street numbers.
- Strips a leading "Name," prefix from address values and cuts a Chinese address before a following " / English address" segment so English addresses are not dragged into the Chinese mask box.
- Address line continuation stops when the next line starts with a new label such as a date-of-birth label; leftover bare-label fragments are no longer masked as addresses.
- Table header/column detection skips sentences with colons, duplicate English translations of headers and normal form lines immediately followed by values, reducing page-tall false column boxes that masked body text.

## 4. Update dialog and release notes display (Windows / Linux / macOS + Android)

- Release-note item tags now distinguish Windows, macOS, Linux and generic Desktop instead of labeling every desktop item as Windows. Sections about real upgrades (such as engine upgrades) are kept, while package/checksum listing sections are excluded from the update list.

## 5. Six-platform parity

- Windows portable exe, Microsoft Store MSIX (1.4.1224.0), Linux AppImage, Android APK, WinGet manifests and macOS portable packages are all aligned at 1.4.12.24.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.12.24.exe`
- Windows Store package: `PDFPrivacyMasker_1.4.1224.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.12.24-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.12.24-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.12.24-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.12.24-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (plus `SHA256SUMS-linux.txt` for Linux)


---

# 1.4.12.23（2026-12-25）

**中文** | [English](#141223)

更新级别：建议（第六批中英极端样本修复、更新弹窗改版、macOS 实测修复、内核升级与许可补齐）

> **一句话**：修复中英混排、Tab 分隔、倒装/全大写英文姓名、英文地址前缀与尾段、跨行/跨栏及旋转扫描件等一批漏遮与误伤；更新弹窗按新设计统一（版本差异卡 + 带边框翻页说明框 + 底部双按钮）；修复 macOS 设置页双语标签、窄窗口工具栏挤压、手写模型下载证书校验失败与 App 图标缺失；桌面端 PDF 内核升级至 PyMuPDF 2.3，完整第三方许可随包分发并可在「关于」中查看。六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 修复中英混排、跨行与旋转文档的漏遮（Windows + 安卓）

- 修复 Tab / 全角空格分隔的字段被粘成一个词导致整行漏检（如「姓名:… 护照:…」连写）。
- 英文倒装姓名（O'NEILL, SEAN / LI, NA）、双语标签后的全大写姓名（持卡人/Cardholder: ZHANG SAN）、Given Name 后的中文名（明轩）等不再漏检；Preferred Name 等显示名不再被误打码。
- 出生日期支持「出生日期 DOB：」连写、农历中文数字日期、同一字段内的双格式日期（1991年6月15日 / 15 June 1991）与表格日期列 DD/MM/YYYY。
- 英文地址支持 Flat/Room/Unit/Building 等前缀、中文省份英文邮编尾段（Datong, Shanxi 037000, China）、括号注记与 Add. 缩写；跨栏地址不再把右栏 Address 标签包进同一灰块；公司收件地址（Ship to: ... Ltd.）不再被当个人地址误伤。
- 跨行标签独占行补充护照号、港澳通行证、驾照号与银行卡尾段；括号内英文/拼音转写姓名跨行配对；窄列折行的中英文姓名与地址尾段续接；90° 侧向扫描件的竖排手机号与裸护照号完整遮盖，不再画出横跨页面的巨型灰块；扫描表格按表头列区间拆列识别，表头「DOB」不再被首行日期框压住。

## 2. 更新弹窗全新改版

- 顶部蓝色粗体「发现新版本 vX」+ 右上「以后再说」；「建议更新」胶囊与「本次从 XX 读取」来源行。
- 浅蓝版本差异卡显示「共 N 个版本未更新（当前 → 最新）」与当前页；带边框说明框顶部居中版本号小标签，左右圆形描边箭头可切换更早/更新版本，框内说明可上下滚动，也支持左右滑动。
- 底部并排「立即更新」与「或去浏览器下载」两个大按钮；复制链接移到框下小字行；下载目标始终固定为最新版。关闭仍保留一次挽留提醒。

## 3. macOS 实测问题修复（桌面端）

- 设置页各分组标题按当前语言显示，不再中文/English 同时出现。
- 窄窗口下工具栏按钮保持单行，不再被挤成竖排单字；空间不足时可横向滚动。
- 修复手写体增强模型下载在 macOS 报 SSL CERTIFICATE_VERIFY_FAILED：随包携带 certifi 根证书包，并在证书校验失败时按硬编码 SHA256 校验兜底；模型下载不再反复无效重试。
- 补全 macOS .app 图标（多尺寸 ICNS），应用在访达/启动台中显示自己的图标。
- 全项目统一「macOS」写法。

## 4. 桌面端 PDF 内核升级至 PyMuPDF 2.3（Windows / Linux / macOS Apple Silicon）

- 升级 PyMuPDF 1.28.2 → 2.3，修复文字层处理与渲染相关问题；打包时继续剔除用不到的版面分析模型，安装包体积保持精简。
- macOS Intel（x86_64）特别说明：PyMuPDF 官方从 2.0 起只发布 macOS arm64 预编译包、不再提供 x86_64 预编译包，**Intel 官方支持的最高版本为 1.28.2**，因此 Intel 包已使用官方支持的最高内核 1.28.2（识别规则与各端一致）。
- 桌面端检查更新、IP 归属查询与模型下载统一使用带 CA 证书的 SSL 上下文。

## 5. 第三方许可与版权声明补齐

- 新增 THIRD-PARTY-LICENSES.txt，完整收录 PyMuPDF/MuPDF、Pillow、NumPy、ONNX Runtime、PyInstaller、Python、certifi、PP-OCRv4 模型及安卓端依赖的许可与第三方声明原文，随桌面安装包与 APK 分发。
- 桌面「关于 → 第三方开源组件与许可」与安卓「关于 → 第三方许可」可直接查看全文；安卓打包不再排除 META-INF 下的许可/声明文件。
- 关于页统一为「代码全程由 AI 编写，使用腾讯 WorkBuddy」，模型使用与变更记录见 AI-MODELS.md（按地区与网络自动选择可访问平台）。

## 6. 说明：六端同步

- Windows 便携 exe、微软商店 MSIX（1.4.1223.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.12.23。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.12.23.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1223.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.12.23-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.12.23-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.12.23-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.12.23-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="141223"></a>
## English

**English** | [中文](#141223)

Update level: recommended (batch-6 bilingual edge-case fixes, redesigned update dialog, macOS fixes, engine upgrade and license completeness)

> **In one line**: Fixes missed masks and false positives across bilingual layouts, tab-separated fields, reversed/all-caps English names, English address prefixes and tails, cross-line/cross-column and rotated scans; redesigns the update dialog (version diff card, bordered paged notes frame, dual bottom buttons); fixes macOS bilingual settings labels, squeezed toolbar buttons, model-download certificate failure and missing app icon; upgrades the desktop PDF engine to PyMuPDF 2.3 and bundles complete third-party license texts viewable under About. Shipped across all six platforms.

> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md).

## 1. Fixed missed masks on bilingual, wrapped and rotated documents (Windows + Android)

- Fixed fields separated by tabs or full-width spaces being glued into one word and skipped entirely (e.g. name and passport fields on one line).
- Reversed English names (O'NEILL, SEAN / LI, NA), all-caps names after bilingual labels (Cardholder: ZHANG SAN) and Chinese given names after Given Name are now detected; display names such as Preferred Name are no longer masked.
- Birth dates now support combined Chinese/English labels, lunar Chinese-numeral dates, dual-format dates in one field (1991年6月15日 / 15 June 1991) and DD/MM/YYYY table columns.
- English addresses now support Flat/Room/Unit/Building prefixes, Chinese-province English postcode tails (Datong, Shanxi 037000, China), parenthesized notes and Add. abbreviations; cross-column addresses no longer swallow the right-column Address label; company shipping addresses (Ship to: ... Ltd.) are no longer masked as personal addresses.
- Label-only lines now also cover passport numbers, Mainland Travel Permits, driver licence numbers and bank-card tails; parenthesized romanized names are paired across lines; wrapped names and address tails in narrow columns are joined; sideways 90° scans fully mask vertical phone numbers and bare passport numbers without drawing page-wide grey blocks; scanned tables split columns by header intervals so the DOB header is no longer covered by the first row's date box.

## 2. Redesigned update dialog

- Blue bold "New version vX" title with "Later" at top right; "Suggested" pill and "Read from XX" source line.
- Light-blue version diff card showing versions behind and the current page; bordered notes frame with a centered version badge on top, circular outlined arrows on both sides to switch older/newer, scrollable notes inside and horizontal swipe support.
- Two large bottom buttons side by side: "Update now" and "Or download in browser"; Copy link moved to a small row below the frame; download target stays fixed to the latest version. Closing still keeps one retention prompt.

## 3. macOS fixes (desktop)

- Settings section titles follow the active language instead of showing Chinese and English together.
- Toolbar buttons stay on one line in narrow windows instead of squeezing into vertical single characters; the toolbar scrolls horizontally when space runs out.
- Fixed SSL CERTIFICATE_VERIFY_FAILED when downloading the optional handwriting model on macOS: certifi root certificates are bundled, with a hard-coded SHA256-verified fallback if certificate verification fails; pointless repeated retries removed.
- Added the macOS .app icon (multi-size ICNS) so Finder and Launchpad show the app's own icon.
- Unified "macOS" spelling throughout the project.

## 4. Desktop PDF engine upgraded to PyMuPDF 2.3 (Windows / Linux / macOS Apple Silicon)

- Upgraded PyMuPDF 1.28.2 → 2.3 with text-layer and rendering fixes; unused layout-analysis models remain excluded from packages to keep installers small.
- Note for macOS Intel (x86_64): PyMuPDF only ships macOS arm64 prebuilt wheels starting from 2.0 and no longer publishes x86_64 wheels; **1.28.2 is the highest officially supported version on Intel**, so the Intel package uses 1.28.2 (recognition rules are identical across platforms).
- Update checks, IP-region lookup and model downloads now share an SSL context with CA certificates.

## 5. Third-party licenses and copyright notices completed

- Added THIRD-PARTY-LICENSES.txt with full license and third-party notice texts for PyMuPDF/MuPDF, Pillow, NumPy, ONNX Runtime, PyInstaller, Python, certifi, the PP-OCRv4 models and Android dependencies, shipped with desktop installers and the APK.
- Viewable in-app via About → Third-party open-source licenses on desktop and About → Third-party licenses on Android; Android packaging no longer excludes META-INF license/notice files.
- About pages now consistently state that all code is written by AI using Tencent WorkBuddy, with model usage and change history in AI-MODELS.md (auto-selecting a reachable platform by region and network).

## 6. Six platforms in sync

- Windows portable exe, Microsoft Store MSIX (1.4.1223.0), Linux AppImage, Android APK, WinGet manifests and macOS portable zips are all version 1.4.12.23.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.12.23.exe`
- Microsoft Store package: `PDFPrivacyMasker_1.4.1223.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.12.23-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.12.23-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.12.23-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.12.23-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (Linux also has `SHA256SUMS-linux.txt`)


# 1.4.12.22（2026-12-24）

**中文** | [English](#141222)

更新级别：建议（低清扫描表格、旋转扫描件与跨行标签识别修复，多类误伤降噪与六端同步）

> **一句话**：修复低清扫描表格地址折行与长姓名漏遮、英文全大写姓名被读成大小写混合漏检、倒置/横置扫描页方向识别与竖排混排误拼假号码；修复标签独占一行时下一行地址/编号漏遮；OCR 遮罩余量按相邻字符夹紧，不再吃掉标签冒号、姓氏右缘和右列文字；六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。

## 1. 修复低清扫描表格的地址与长姓名漏遮（Windows + 安卓）

- 扫描表格里地址单元格折成两行、被 OCR 拆到相邻行时，现在按同一列把上下两段拼成整条地址一起遮；补「区/县 + 街道/路 + 门牌」「区/县 + 乡镇 + 村」这类不带省市名的地址识别。
- 表头被网格线压糊、行首姓名格后面紧跟身份证号或手机号时，按表格行结构识别行首姓名；被折到上一行的少数民族长姓名前半截一并打码。

## 2. 修复低清英文扫描件姓名与英文月份出生日期漏检（Windows + 安卓）

- 打印的全大写英文姓名被 OCR 读成大小写混合时，在「姓名 / Applicant Name」等字段标签后也能整段识别并打码；同时避免把单据参考号里的字母编号误当姓名。
- 出生日期支持英文月份写法（月份全称/缩写在前或在后）以及带括注的日期标签；出生日期列单元格年份必须完整匹配四位年份，避免从正文会议日期里切出半截误判。

## 3. 修复倒置、横置与旋转混排扫描件识别（Windows + 安卓）

- 扫描页 OCR 会先按原方向识别，文字质量偏低时自动尝试 90°、180°、270° 三个方向，取中文词与字段命中得分最高的一向，再把坐标映射回原页。
- 竖排（270° 旋转）文字单独成行处理，不再与横排正文拼出跨页假手机号、画出横跨页面的巨型灰块；180° 旋转行的姓名边界按反向行取框。

## 4. 修复标签独占一行、值在下一行的漏遮（Windows + 安卓）

- 「住址」「地址」标签独占一行时，下一行的整条中文/英文地址（含多行地址尾段）现在会续接打码；住院号、门诊号标签行尾的下一行编号同样补齐。
- 「Date of Birth」等英文标签、标签后括注（如公历说明），以及日期值自身跨行（上一行「年+月」、下一行「日」）均能完整遮住。

## 5. 修复 OCR 遮罩侵入标签与相邻列、窄列跨行与编号误认（Windows + 安卓）

- 扫描件号码/地址遮罩余量改为按相邻非空字符动态夹紧：左扩不越过标签冒号、右扩不越过右侧列注；身份证号不再在扫描前额外外扩一整字宽，避免吃掉「身份证号：」标签。
- 地址右边界截断规则同样作用于标签后地址值，OCR 把表格横线读成「一一/——」时不再把右侧列注（如「存档」）吞进地址灰块。
- OCR 字框互相压盖时，姓名起点按真实字距判断是否需要纠偏，正常排版的姓名不再被啃掉姓氏右缘（默认只遮名字时姓氏完整保留）。

## 6. 修复编号粘连、编号字段与多类误伤降噪（Windows + 安卓）

- 表格相邻单元格无分隔粘成「日期 + 手机号」「长数字串」时，按「先 18 位身份证（含校验位异常）→ 再银行卡 Luhn → 最后手机号」顺序拆分；新增「日期直接粘连 11 位手机号」的拆分。
- 不动产单元号/代码、宗地号、房权证号、工号、学号后的值不再被当成地址、手机号或证件号认领；中国护照标签（护照号码/护照号/护照及中英混写）识别的护照号归入证件号打码。
- 手机号支持带 +86 国家码前缀；不换行空格或空格夹在邮箱本地部分中间时按整段邮箱打码（标签兜底先于裸邮箱匹配，避免只遮后半截）。
- 用间隔号连接的公文短语、单据标题不再被误判为间隔号人名；英文机构名（药房/诊所/公司名等）语境过滤，非隐私学科与课程词组不再被当成英文姓名。
- 新增少数民族带间隔号的多段长姓名、「姓名 / Name」混写标签、患者/就诊人/伤者等人称角色标签与跨行值识别；姓名遮罩右边界仍只取姓名自身字框。

## 7. 说明：六端同步

- Windows 便携 exe、微软商店 MSIX（1.4.1222.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.12.22。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.12.22.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1222.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.12.22-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.12.22-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.12.22-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.12.22-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="141222"></a>
## English

**English** | [中文](#141222)

Update level: recommended (low-resolution table, rotated-scan and cross-line label fixes, false-positive cleanup across all six platforms)

> **In one line**: Fixes missing wrapped address cells and long names on low-resolution scanned tables, mixed-case all-caps names and English-month birth dates on English scans, orientation detection on upside-down/sideways scans and false cross-direction phone numbers; fixes values on the line below label-only lines; clamps OCR mask margins to neighboring characters so label colons, surnames and right-column notes stay clean. Shipped across all six platforms.

> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md).

## 1. Fixed missing addresses and long names on low-resolution scanned tables (Windows / Linux / macOS / Android)

- When an address cell wraps onto two lines that OCR splits across adjacent lines, the upper and lower segments in the same column are now joined and masked as one full address; added address patterns for district/county + street or road + number and district/county + township + village without a city prefix.
- When the table header is blurred by grid lines, a name cell at the start of a row (followed by an ID number or phone number) is recognized from row structure; long names wrapped across two rows are masked together.

## 2. Fixed missing names and English-month birth dates on low-resolution English scans (Windows / Linux / macOS / Android)

- Printed all-caps English names misread by OCR as mixed case are now recognized as a whole after name labels (such as Applicant Name); letter prefixes of reference numbers are no longer mistaken for names.
- Birth dates now support English month names (month-first or day-first) and parenthesized notes after birth labels; birth-date columns require a full four-digit year so partial slices of ordinary meeting dates are not misdetected.

## 3. Fixed upside-down, sideways and mixed-rotation scans (Windows / Linux / macOS / Android)

- OCR first reads a page at its original orientation and, when text quality scores low, tries 90, 180 and 270 degrees, keeping the orientation with the best word/field score and mapping coordinates back to the original page.
- Vertically rotated (270 degree) text is kept on separate lines so it no longer combines with horizontal text into giant cross-page fake phone numbers; name boundaries on 180-degree rows follow the reversed direction.

## 4. Fixed missing values when labels sit alone on their own line (Windows / Linux / macOS / Android)

- When an address label occupies a line by itself, the Chinese or English address on the next line (including wrapped tails) is now masked; inpatient/outpatient numbers under their labels are also covered.
- English labels such as Date of Birth, parenthesized notes after birth labels, and date values split across lines (year-month above, day below) are all masked completely.

## 5. Fixed masks intruding into labels or adjacent columns, and narrow-column wrapping (Windows / Linux / macOS / Android)

- OCR margins for numbers and addresses now clamp to neighboring non-whitespace characters: left expansion never crosses the label colon and right expansion never crosses right-hand column notes; ID numbers no longer get an extra character-width expansion before clamping.
- Address tail trimming now applies to label-led addresses too, so table rules misread as repeated dashes by OCR no longer pull right-hand notes such as archive labels into the address mask.
- When OCR character boxes overlap, name starts are checked against the true character pitch before pitch correction, so surnames on normal layouts are no longer clipped when only given names are masked.

## 6. Fixed concatenated number fields and multi-type false-positive cleanup (Windows / Linux / macOS / Android)

- When adjacent table cells merge into date-plus-phone or long digit runs, splitting now prefers 18-digit ID numbers (including bad checksums) over bank-card Luhn matches and phone numbers; a dedicated date-plus-11-digit-phone pattern is included.
- Values after real-estate unit codes, parcel numbers, property certificate numbers, employee IDs and student IDs are no longer claimed as addresses, phones or ID numbers; Chinese passport labels are recognized as ID numbers.
- Mobile numbers with a +86 country-code prefix are supported; non-breaking spaces or regular spaces inside the local part of an email are masked as one whole email (label fallback runs before bare email matching).
- Phrases joined by an interpunct and document titles are no longer misclassified as interpunct names; organization contexts (pharmacy, clinic, company names) are filtered out and non-private subject/course terms are not treated as English names.
- Added multi-part long ethnic names with interpuncts, bilingual name labels, and patient/visitor/injured-person role labels with cross-line values; name masks still use the name's own character boxes.

## 7. Six platforms in sync

- Windows portable exe, Microsoft Store MSIX (1.4.1222.0), Linux AppImage, Android APK, WinGet manifests and macOS portable zips are all version 1.4.12.22.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.12.22.exe`
- Microsoft Store package: `PDFPrivacyMasker_1.4.1222.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.12.22-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.12.22-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.12.22-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.12.22-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (Linux also has `SHA256SUMS-linux.txt`)

---

# 1.4.12.21（2026-12-24）

**中文** | [English](#141221)

更新级别：建议（地址与跨行字段识别修复、英文单据误伤降噪与六端同步）

> **一句话**：修复中文地址在「街道」后提前截断、门牌楼栋尾段残留；修复出生日期标签与日期值跨行时漏检；补全低清扫描件英文全大写姓名与驾照号识别；减少英文发票/药房/学科词和中文「于每月」类词组误当姓名；六端同步发布。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)。

## 1. 修复：中文地址「街道 + 门牌号」之间带空格时提前截断（Windows / Linux / macOS / 安卓）

- 地址里「街道」与门牌数字之间、以及号院/单元/楼栋之间带空格（例如「××街道 55 号院 4 单元」这类排版）时，以前只遮到「街道」，后面的门牌、单元、室号残留在明文里。
- 现在整条地址连续遮罩到底；同时支持「住址 / Address」这类中英双语标签和「坐落」类合同字段标签后的整段地址识别。

## 2. 修复：出生日期标签与值跨行时漏检（Windows / Linux / macOS / 安卓）

- 「出生日期」标签排在上一行行末、完整日期值独占下一行时，现在会跨行续接，把下一行的日期值整体打码（文字层与扫描件 OCR 行都支持）。

## 3. 修复：低清扫描件英文全大写姓名与驾照号漏检（Windows / Linux / macOS / 安卓）

- OCR 把英文姓名两个大写单词之间的空格吞掉、连成一个全大写长词时，在「姓名」类字段标签（含 Applicant Name 等复合标签）后也能整段识别并打码。
- 驾照号标签与号码之间被 OCR 多识别出一个短横时，现在能正确捕获号码主体并打码。

## 4. 修复：单据标题、药房词与学科词误当英文姓名（Windows / Linux / macOS / 安卓）

- 英文发票的标题、发票号前缀、表头价格列，患者表单里的「Preferred Pharmacy」类标签与药房名中的药房词，以及简历副标题里的学科分析类词组，不再被当成英文人名打码；真实英文姓名仍正常识别。

## 5. 修复：介词时间组合与单据表头跨行误拼中文姓名（Windows / Linux / macOS / 安卓）

- 合同正文里「于每月 / 于当月」这类介词加时间词的组合，不再被当成中文姓名遮掉。
- 上一行末尾是单据词「单」、下一行以「申请」或「申请单号」类表头开头时，不再跨行拼出假姓名去误遮表头首字。

## 6. 修复：宽字距扫描件英文地址末尾字符残留（Windows / Linux / macOS / 安卓）

- 扫描件字母间距拉得很宽时，OCR 容易漏掉或挤偏行尾最后一个字符；地址灰块右侧的余量相应加大，确保末尾门牌/单元号数字完整盖住，不再留半个字在框外。

## 7. 说明：六端同步

- Windows 便携 exe、微软商店 MSIX（1.4.1221.0）、Linux AppImage、Android APK、WinGet 清单与 macOS 便携包统一为 1.4.12.21。

## 安装包与校验

- Windows 便携版：`PDFPrivacyMasker-1.4.12.21.exe`
- Windows 商店包：`PDFPrivacyMasker_1.4.1221.0_x64.msix`
- Linux：`PDFPrivacyMasker-1.4.12.21-x86_64.AppImage`
- Android：`PDFPrivacyMasker-1.4.12.21-arm64.apk`
- macOS（Apple Silicon）：`PDFPrivacyMasker-1.4.12.21-macos-arm64.zip`
- macOS（Intel）：`PDFPrivacyMasker-1.4.12.21-macos-x64.zip`
- 校验值：`SHA256SUMS.txt`（Linux 另有 `SHA256SUMS-linux.txt`）

---

<a id="141221"></a>
## English

**English** | [中文](#141221)

Update level: recommended (address and cross-line field fixes, English form word false-positive cleanup; all six platforms)

> **In one line**: Fixes Chinese addresses being cut off right after the street word, cross-line birth dates being missed, all-caps English names and driver's license numbers on low-resolution scans, and false name matches on invoice/pharmacy/subject words and certain Chinese time phrases; shipped together across all six platforms.

> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md).

## 1. Fixed: Chinese address cut off after the street word when spaces follow (Windows / Linux / macOS / Android)

- When a space separates the street word from the house number, or separates the compound/unit/building numbers (e.g. "…Street 55, Compound 4, Unit 701" in Chinese spacing), redaction used to stop at the street word and leave the numbers visible.
- The full address is now masked continuously, and bilingual labels ("住址 / Address") plus contract wording ("坐落") are recognized as whole address segments.

## 2. Fixed: birth date missed when label and value wrap onto two lines (Windows / Linux / macOS / Android)

- When the birth-date label sits at the end of one line and the complete date value occupies the next line alone, the date on the next line is now masked as a whole (both text-layer PDFs and OCR lines on scans).

## 3. Fixed: all-caps English name and driver's license number missed on low-dpi scans (Windows / Linux / macOS / Android)

- When OCR drops the space inside an all-caps English name and merges it into one long token, it is now recognized after name labels (including compound labels like "Applicant Name") and redacted.
- A stray dash misread by OCR between a driver's license label and its number is now skipped so the license number itself is captured.

## 4. Fixed: invoice headers, pharmacy words and subject phrases misread as English names (Windows / Linux / macOS / Android)

- Invoice titles, invoice-number prefixes and price column headers, "Preferred Pharmacy" style labels and pharmacy names on patient forms, and academic subject phrases in resume subtitles are no longer masked as personal names; real English names are still detected.

## 5. Fixed: Chinese preposition-time phrases and cross-line form headers misread as names (Windows / Linux / macOS / Android)

- Time phrases such as "at the beginning of every month" patterns with Chinese prepositions are no longer masked as personal names.
- A form-header ending in the Chinese character for "form" on one line no longer combines across the line break with the leading character of a following "application number" label to create a false name over the header.

## 6. Fixed: trailing character of wide-tracked scanned address left uncovered (Windows / Linux / macOS / Android)

- On scans with wide letter spacing, OCR can drop or misplace the last glyph of an address. The right margin of the address mask is widened so a trailing unit/street number (such as the digit after "Suite") is fully covered.

## 7. Six platforms in sync

- Windows portable exe, Microsoft Store MSIX (1.4.1221.0), Linux AppImage, Android APK, WinGet manifests and macOS portable zips are all version 1.4.12.21.

## Packages and checksums

- Windows portable: `PDFPrivacyMasker-1.4.12.21.exe`
- Microsoft Store package: `PDFPrivacyMasker_1.4.1221.0_x64.msix`
- Linux: `PDFPrivacyMasker-1.4.12.21-x86_64.AppImage`
- Android: `PDFPrivacyMasker-1.4.12.21-arm64.apk`
- macOS (Apple Silicon): `PDFPrivacyMasker-1.4.12.21-macos-arm64.zip`
- macOS (Intel): `PDFPrivacyMasker-1.4.12.21-macos-x64.zip`
- Checksums: `SHA256SUMS.txt` (Linux also has `SHA256SUMS-linux.txt`)

---

# 1.4.12.20（2026-12-23）

**中文** | [English](#141220)

更新级别：建议（更新说明窗口、版本差异统计、商店版提示与跨行打码修复，五端同步）

> **一句话**：更新弹窗的说明区改为限高内部滚动、「立即更新」按钮常显；版本差异数量按实际版本列表逐一统计；微软商店版补充更新延迟说明与引导；修复行距极紧时灰块竖跨两行；关于窗口补充 CNB / AtomGit 镜像。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)。

## 1. 更新弹窗：说明再长也能直接看到「立即更新」（Windows + 安卓）

- Windows：自动检查更新的弹窗改为固定尺寸，标题区与底部按钮固定，只有中间的更新说明区内部滚动。
- 安卓：更新弹窗标题与底部「立即更新」区域固定，中间说明文字内部滚动，竖屏/横屏按钮都直接可见。
- 只改弹窗布局与滚动，更新检查、接口自动切换与下载流程不变。

## 2. 版本差异数量按实际版本列表逐一统计（Windows + 安卓）

- 「落后 N 个版本」按仓库里实际存在的版本列表逐一统计，不再用版本号数字相减（如实际有 1.4.12.10/12/13/15/16/17/18/19，当前 1.4.12.10 为落后 7 个版本，不是 19−10=9）。
- CNB / AtomGit 更新清单保留全部历史版本，不再因只留最近几个版本把数量算少。

## 3. 微软商店版：更新延迟说明与引导

- 商店版检查到云端有新版本时说明：这里只是比对云端版本号，不代表商店已上架新版；商店版更新由微软商店审核分发，可能延迟，以 Microsoft Store 页面为准。
- 商店页有更新时直接前往 Microsoft Store 更新；暂时没有时提示等待 1～3 天大概率完成更新（微软需审核），并说明商店版可能积累多个版本后统一上传。
- 程序不替商店版下载或安装，也不替用户判断商店是否已上架。

## 4. 修复：行距极紧时打码块竖跨两行（扫描件）

- 行距极紧、OCR 把相邻两行并成一个检测框时，横平的框按行拆开报行带，灰块不再竖跨两行；透视/歪斜的拍照件仍保留整框采信。

## 5. 关于窗口补充 CNB / AtomGit 镜像

- 桌面关于窗口与命令行 about 新增 CNB、AtomGit 镜像入口（条目多时折叠显示），安卓关于窗口同步。

## 6. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1220.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.20。

## 7. macOS 便携包（本版补传）

- 新增 `PDFPrivacyMasker-1.4.12.20-macos-arm64.zip`（Apple Silicon）与 `PDFPrivacyMasker-1.4.12.20-macos-x64.zip`（Intel），解压得到「PDF隐私打码工具.app」，拖进「应用程序」即可使用；未做 Apple 签名与公证，首次打开需右键 →「打开」。
- macOS 适配（应用数据目录、默认浏览器打开、文件夹选择框、应用内更新替换 .app）随本版一并入库。

---

<a id="141220"></a>
## English

**English** | [中文](#141220)

Update level: recommended (update dialog, version gap counting, Store edition notice and cross-row masking fixes; all five channels)

> **In one line**: The update dialog's notes area now scrolls inside a fixed-size window with the Update button always visible; the version gap is counted from the actual version list; the Microsoft Store edition explains update delays; a fixed cross-row mask block on tightly-spaced scans; About now lists the CNB / AtomGit mirrors.

> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md).

## 1. Update dialog: the Update button is always visible (Windows + Android)

- Windows: the auto-update dialog has a fixed size — title and bottom buttons stay put, only the notes area scrolls internally.
- Android: the update dialog keeps the title and bottom Update area fixed while the notes scroll inside.
- Layout and scrolling only; update checks, automatic source fallback and downloading are unchanged.

## 2. Version gap counted from the actual version list (Windows + Android)

- "N versions behind" counts the versions that actually exist in the repository instead of subtracting version numbers (with 1.4.12.10/12/13/15/16/17/18/19, being on 1.4.12.10 shows 7 versions behind, not 19−10=9).
- The CNB / AtomGit update manifest keeps the full version history.

## 3. Microsoft Store edition: update delay notice and guidance

- The Store build explains that it only compares cloud version numbers, which does not mean the Store has published the update; Store updates are reviewed and distributed by Microsoft and may lag — the Microsoft Store page is what counts.
- Update directly from the Store page when it shows an update; if not yet, wait 1–3 days (Microsoft review) — the Store build may batch several versions into one upload.
- The app never downloads or installs for the Store edition and never claims to know whether the Store has published the update.

## 4. Fixed: mask block spanning two rows on tightly-spaced scans

- Level boxes merging two tightly-spaced lines are split per line so the mask covers only that line; perspective/skewed photos still keep the whole box.

## 5. About window lists the CNB / AtomGit mirrors

- Desktop About window and CLI about add CNB and AtomGit mirror entries (collapsed when many); Android About dialog matches.

## 6. All five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1220.0), Linux AppImage, Android APK and WinGet manifests are all 1.4.12.20.

## 7. macOS portable builds (added to this release)

- `PDFPrivacyMasker-1.4.12.20-macos-arm64.zip` (Apple Silicon) and `PDFPrivacyMasker-1.4.12.20-macos-x64.zip` (Intel) unpack to "PDF隐私打码工具.app" — drag it into Applications and run; unsigned and not notarized, so right-click → Open on first launch.
- The macOS port (app data directory, default-browser launch, folder picker, in-app update replacing the .app) ships in this release.

---

# 1.4.12.19（2026-12-21）

**中文** | [English](#141219)

更新级别：建议（更新源支持自动或强制指定四源之一，五端同步）

> **一句话**：更新检查与安装包下载可在「自动」之外强制指定 Gitee / CNB / AtomGit / GitHub 任一源；默认仍是自动，按四维规则选源并四源回退，两端一致，官网与 README 同步更新。

> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)。

## 1. 新增：更新源可选「自动」或强制指定四源之一（Windows + 安卓）

- **默认仍是自动**：延续四维综合判定（系统语言、地区、时区、IP 归属）；国内按 Gitee → CNB → AtomGit → GitHub 回退，海外按 GitHub → Gitee → CNB → AtomGit 回退。
- **可强制指定某个源**：设置 → 更新源新增 Gitee / CNB / AtomGit / GitHub 四个强制选项（与「自动（按规则）」并列）。更新检查、安装包候选下载地址、手写增强模型包下载都优先走该源；该源连不上或限流时仍按 Gitee → CNB → AtomGit → GitHub 补位，并在结果里写明实际使用的源。
- **两端同步**：桌面端与安卓端设置均为同样五个选项，默认「自动（按规则）」，已有配置无需迁移。

## 2. 说明：官网与 README 多平台规范

- 官网首页顶部「去仓库」菜单与页脚「关于这个项目」新增 CNB、AtomGit 两个独立入口，JSON-LD sameAs 同步，中英文页一致。
- README 置顶补 CNB、AtomGit 仓库链接与首次创建日期（北京时间 2026年12月21日）；README 仓库内图片统一改为绝对地址，修复 CNB / AtomGit 部分图片无法显示。

## 3. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1219.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.19。

---

<a id="141219"></a>
## English

**English** | [中文](#141219)

Update level: recommended (update source can stay on Auto or force one of four sources; all five channels)

> **In one line**: Update checks and installer downloads can force Gitee, CNB, AtomGit or GitHub, or stay on Auto with four-source fallback; docs updated too.

> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md).

## 1. New: update source can stay on Auto or force one of four sources (Windows + Android)

- **Auto remains the default**: the four-signal scoring (system language, region, time zone, IP country) is unchanged; domestic environments fall back Gitee → CNB → AtomGit → GitHub and overseas Auto picks GitHub → Gitee → CNB → AtomGit.
- **Force a specific source**: Settings → Update source adds Gitee, CNB, AtomGit and GitHub choices next to "Auto (by rules)". Update checks, installer candidate URLs and the handwriting model download try the forced source first; if unreachable or rate-limited the other sources are tried in Gitee → CNB → AtomGit → GitHub order and the result states the source actually used.
- **Both platforms**: desktop and Android offer the same five choices and default to Auto; existing settings need no migration.

## 2. Note: website and README multi-platform rules

- Website header repository menu and footer About links include CNB and AtomGit; JSON-LD sameAs lists both repositories, in both Chinese and English pages.
- README top lists CNB and AtomGit repositories with creation date (Beijing time, 2026年12月21日); in-repo README images now use absolute URLs so they load on CNB and AtomGit.

## 3. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1219.0), Linux AppImage, Android APK and the WinGet manifest are all 1.4.12.19.

# 1.4.12.18（2026-12-21）

**中文** | [English](#141218)

更新级别：建议（下载源与更新检查新增 CNB / AtomGit 镜像，五端同步）

> **一句话**：新增 CNB 与 AtomGit 下载镜像：更新检查、安装包与手写模型下载按 Gitee→CNB→AtomGit→GitHub 依次回退，官网同步展示。

## 1. 新增：CNB 与 AtomGit 镜像（四源优先链）

- **下载源顺序**：国内默认 Gitee → CNB → AtomGit → GitHub，逐源重试与回退；海外/显式 GitHub 时 GitHub 第一，回退 Gitee → CNB → AtomGit；显式 Gitee 保持国内顺序。语言/地区/时区/IP 四维判定不变。
- **自动检查更新**：四源检查；CNB / AtomGit 读取各自仓库公开的 `update-manifest.json`（匿名可读、客户端无令牌），附件地址按当前镜像生成。
- **下载安装包**：桌面端与安卓端候选地址按四源顺序生成；桌面换源时先探测优先镜像附件是否存在。
- **下载模型权重**：手写增强模型包同步发布到 CNB 与 AtomGit，模型下载同样按四源顺序回退，两端一致。
- **官网 HTML**：Windows 下载菜单新增 CNB、AtomGit 发布页入口，英文页同步；Gitee 仍为国内首推。

## 2. 说明：四平台代码同步

- 从 1.4.12.18 起，代码更新同步 GitHub、Gitee、CNB（cnb.cool）、AtomGit（atomgit.com）四个平台，发布附件同步上传四平台 Release（Gitee 维持只留最新两版附件）。

## 3. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1218.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.18。

---

<a id="141218"></a>
## English

**English** | [中文](#141218)

Update level: recommended (CNB and AtomGit mirrors for downloads and update checks, all five channels)

> **In one line**: Adds CNB and AtomGit mirrors for update checks, installer and model downloads with Gitee-first fallback chain; website updated.

## 1. New: CNB and AtomGit mirrors (four-source chain)

- **Order**: domestic defaults Gitee -> CNB -> AtomGit -> GitHub with per-source retry and fallback; overseas or explicit GitHub puts GitHub first with fallback GitHub -> Gitee -> CNB -> AtomGit; explicit Gitee keeps the domestic order. The four-signal scoring is unchanged.
- **Update checks**: four sources; CNB and AtomGit read the public `update-manifest.json` in each repository (anonymous, no token in the client) and build asset URLs for that mirror.
- **Installer downloads**: desktop and Android candidate URLs follow the four-source order; the desktop probes preferred mirrors before choosing a URL after a fallback.
- **Model weights**: the handwriting model package is published to CNB and AtomGit too and downloaded with the same fallback chain on both platforms.
- **Website HTML**: the Windows download menu adds CNB and AtomGit release-page entries with the English page updated; Gitee stays the recommended domestic option.

## 2. Note: four-platform code sync

- Starting with 1.4.12.18 code updates are pushed to GitHub, Gitee, CNB (cnb.cool) and AtomGit (atomgit.com), and release assets are uploaded to all four (Gitee keeps only the latest two versions' assets).

## 3. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1218.0), Linux AppImage, Android APK and the WinGet manifest are all 1.4.12.18.
# 1.4.12.17（2026-12-21）

**中文** | [English](#141217)

更新级别：建议（下载源综合判定升级，默认国内优先，五端同步）

> **一句话**：统一下载源多维判定：默认国内优先（Gitee），综合语言、地区、时区与 IP 归属评分，覆盖更新检查、安装包与手写模型下载。

## 1. 调整：资源来源多维判定（默认国内优先）

- **默认国内优先**：所有下载相关逻辑默认先走国内资源（Gitee）；证据不足时不会被带到可能连不上的 GitHub。
- **多维加权，不靠单一条件**：系统语言、系统地区、时区、公网 IP 归属四维评分（底分 +2、总分 ≥ 1 为国内环境）。任一维度缺失记 0 分，全部缺失仍默认国内；只有多项信号综合指向海外才把 GitHub 放前面。界面语言不参与判定。
- **典型结果**：中文/中国地区/东八区/国内 IP → Gitee；全外语/海外地区/海外时区/海外 IP → GitHub；外语系统 + 海外时区 + 国内 IP → Gitee；中文系统 + 海外时区 + 海外 IP → GitHub。
- **用户设置仍优先**：设置里显式选「Gitee」或「GitHub」按设置走；「自动 / auto」才走多维判定。
- **下载顺序同步**：国内环境 Gitee 在前、GitHub 回退；海外环境 GitHub 在前、Gitee 回退；每个源失败自动重试一次再换下一个。

## 2. 覆盖范围（五端一致）

- 桌面端更新检查、安装包候选地址、手写增强模型包下载均复用 `pdfmask_update` 的统一判定；
- 安卓端更新检查、安装包候选地址、手写增强模型包下载均使用 `DownloadSource`（权重与桌面逐项一致）；
- 官网静态页下载入口保持 Gitee 优先、GitHub 备选。

## 3. 隐私说明

- IP 归属查询仅在后台线程、12 小时缓存过期时发起，只请求公开国内归属服务，仅发送 IP 本身；不发送文档、文件名或路径；缓存只保存「国内/海外」状态与时间戳，不保存 IP。查询失败仅该项记 0 分，不阻断功能。

## 4. 修复与文档

- 修复安卓界面截图测试缺少「手写增强」回调参数导致单测编译失败的问题。
- 更新弹窗限流换源提示不再写死「优先 Gitee」，改为「下载优先源不变」。
- 新增 `docs/22-下载源多维判定与国内优先原则.md`，`AGENTS.md` 固定后续新增下载场景必须遵循该原则；桌面 `dev/test_source_pick.py` 与安卓 `DownloadSourceTest` 覆盖评分矩阵、解析器与候选排序。

## 5. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1217.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.17。

---

<a id="141217"></a>
## English

**English** | [中文](#141217)

Update level: recommended (multi-signal download source selection, domestic-first by default, all five channels)

> **In one line**: Unified multi-signal download source picker: Gitee first by default using language, region, timezone and IP location across all five channels.

## 1. Changed: multi-signal source selection (domestic-first by default)

- **Domestic first by default**: all download paths prefer the domestic mirror (Gitee); without enough evidence a user is never sent to a possibly unreachable GitHub.
- **Weighted, never single-signal**: system language, system region, timezone and public-IP location are scored together (base +2, score >= 1 means domestic). Missing signals score 0; if all are missing the default stays domestic; GitHub goes first only when several signals jointly point overseas. UI language never influences the decision.
- **Typical outcomes**: Chinese / China region / UTC+8 / China IP -> Gitee; all-foreign -> GitHub; foreign language and timezone with China IP -> Gitee; Chinese UI with foreign timezone and foreign IP -> GitHub.
- **Explicit user choice wins**: a Gitee or GitHub setting in options is respected; only "auto" uses the multi-signal decision.
- **Matching download order**: domestic environment puts Gitee first with GitHub fallback; overseas environment puts GitHub first with Gitee fallback; each source retries once before switching.

## 2. Coverage (all five channels)

- Desktop update checks, installer candidate URLs and the handwriting model package all reuse the unified decision in `pdfmask_update`;
- Android update checks, installer candidate URLs and the handwriting model package use `DownloadSource` with identical weights;
- Static website download entry points keep Gitee first and GitHub as fallback.

## 3. Privacy

- The IP-location lookup runs only on a background thread when the 12-hour cache expires, against public domestic services, sending only the IP itself; no document, file name or path is sent; the cache stores only the domestic/overseas state and timestamp, never the IP. Failure scores 0 for that dimension and blocks nothing.

## 4. Fixes and docs

- Fixed the Android UI screenshot test missing the handwriting callback parameter.
- The update dialog's rate-limit fallback text no longer hard-codes Gitee; it says the download preference is unchanged.
- Added `docs/22-下载源多维判定与国内优先原则.md` and recorded the rule in `AGENTS.md` for all future download paths; desktop `dev/test_source_pick.py` and Android `DownloadSourceTest` cover the score matrix, parsers and candidate ordering.

## 5. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1217.0), Linux AppImage, Android APK and the WinGet manifest are all 1.4.12.17.

# 1.4.12.16（2026-12-21）

**中文** | [English](#141216)

更新级别：建议（新增「手写体增强（实验）」功能，五端同步）

> **一句话**：新增「手写体增强（实验）」按钮：默认扫描完成后，按需下载轻量开源模型包，基于已有结果再扫一遍只补新命中，不改动、不删除已有结果。

## 1. 新增：手写体增强（实验）

- **入口**：桌面端操作栏「手写体增强（实验）」、安卓端文档页顶部「手写增强 / Handwriting」。
- **工作方式**：先完成默认扫描；点击手写增强后，在本机用 PP-OCRv6_small（检测 + 识别，ONNX，Apache-2.0）单独再识别一遍，只补充默认扫描没命中的手写/低质量文字。
- **增量合并**：与当前已有结果（含旧项、已取消项、手动框选项）按重叠去重，新命中才追加，旧结果一律保留；重复点击不会重复添加；落在橡皮擦区域的命中跳过。
- **兼容既有操作**：新命中带「手写」标签，支持勾选、取消、撤销/重做（整批恢复）、橡皮擦、手动框选与双击取消。
- **扫描范围**：可选「全部页面」或「自选页面」（复用按页导出的缩略图选页交互）。
- **模型按需下载**：压缩包约 24.9 MB（解压约 30 MB），下载前明示体积、来源与许可；下载后校验大小与 SHA256；模型存放在用户数据目录，应用升级不丢失；全程离线推理，不上传文档。下载地址见 `release/v1.4.12.16/RELEASE-NOTES.md`。

## 2. 说明：实验功能与准确率

- 手写体识别天生不如印刷体，连笔、潦草字迹仍可能漏识别；重要文档请人工复核。

## 3. 修复：更新检查

- 两端更新检查忽略预发布 Release（模型附件 Release 不再被误判为新版本），桌面端不再把非点分版本号误读成版本。

## 4. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1216.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.16。

---

<a id="141216"></a>
## English

**English** | [中文](#141216)

Update level: recommended (new experimental "Handwriting enhancement" feature on all five channels)

> **In one line**: Adds the experimental "Handwriting enhancement" button: after the normal scan, download a small open-source model package on demand and run a second local pass that only adds new hits, never removing or modifying existing results.

## 1. New: Handwriting enhancement (experimental)

- **Where**: "手写体增强（实验）" in the desktop action bar; "手写增强 / Handwriting" at the top of the document screen on Android.
- **How**: run the normal scan first; the experimental pass then runs PP-OCRv6_small (detection + recognition, ONNX, Apache-2.0) locally and only adds handwriting/low-quality text the normal scan missed.
- **Incremental merge**: new hits are de-duplicated against every existing finding (including cancelled, manual and old items); existing results are kept; repeated runs add nothing; hits inside eraser areas are skipped.
- **Works with existing tools**: new hits carry a "手写" tag and support selection, cancel, undo/redo (batch restore), eraser, manual box and double-click cancel.
- **Scope**: all pages or selected pages (reusing the per-page export thumbnail picker).
- **On-demand model download**: about 24.9 MB download (about 30 MB unpacked); size, source and license are shown before download; size and SHA256 are verified; stored in the user data directory and survives app updates; fully offline, no documents uploaded.

## 2. Note: experimental accuracy

- Handwriting recognition is less accurate than print; messy or cursive writing may still be missed. Review important documents manually.

## 3. Fixed: update check

- Both updaters now ignore pre-release releases; the desktop updater no longer parses non-dotted tags as versions.

## 4. Note: five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1216.0), Linux AppImage, Android APK and the WinGet manifest are all 1.4.12.16.

# 1.4.12.15（2026-12-20）

**中文** | [English](#141215)

更新级别：建议（英文扫描/证件/卡片多项 P0 修复）

> **一句话**：修复英文扫描件丢空格、全大写/跨行/倒序/重音姓名、测试卡只遮后半、英文角色后中文名与多国地址残留，两端同步。

## 1. 修复：英文 OCR 与规则

- **扫描件英文丢空格**：OCR 返回前按标点/字段标签/大小写/数字/词表补回英文词间空格，英文姓名、地址、分组卡号在纯扫描与内嵌图里恢复命中。
- **英文姓名**：补齐全大写、称谓+姓名、倒序（姓, 名）、重音/拉丁扩展字符、撇号/连字符单姓、首字母+姓、前缀姓与跨行姓名；中英混排英文角色后的中文姓名也识别。
- **英文误报收窄**：职位/部门/合同术语/票据/表头词入停用表，20 个英文合同短语不再被当姓名。
- **号码/证件/银行卡**：护照号、MRZ、驾照标签、银行账号标签、免费电话/国际号码、空格 SSN 兜底；去掉测试卡低熵过滤，补 Amex 4-6-5 分组与 15~19 位校验，不再只遮尾部。
- **地址**：多国邮编（US/CA/UK/AU）、P.O. Box、Suite/Building/Floor 续段、州缩写缺邮编、标签整段捕获与跨行续行。
- **内嵌图 OCR**：混合页大图区域按默认与 1.8 倍各识别一次按质量择优，英文名片小字不再糊；单独一行全大写姓名配职务行也遮罩。
- **英文机构名**：Inc./LLC/Ltd/Corp/Corporation/Company 等后缀按 company 遮。

## 2. 修复：安卓端同步

- 安卓文字层同步上述全部英文规则、英文姓名跨行合并、英文地址跨行承接与银行卡测试卡判定；`NameScanTest` 补 4 个英文用例。

## 3. 说明：版本号

- 多枚 P0（扫描英文姓名/卡号半遮/内嵌图等），按规则自 1.4.12.10 起进两位：1.4.12.13 → 1.4.12.15。

## 4. 说明：尚未覆盖

- 强透视/大角度斜拍、双栏列切分、手写批注区；低置信度提示/疑似名单界面；极端残损 OCR（物理重叠字）无法还原原文。

## 5. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1215.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.15。

---

<a id="141215"></a>
## English

**English** | [中文](#141215)

> **In one line**: Fix English scanned documents losing spaces, all-caps/cross-line/reverse/accented names, test cards half-masked, Chinese names after English roles and international address tails, on both desktop and Android.

## 1. Fixed: English OCR and rules

- OCR now restores spaces between English words by punctuation, field labels, case/digit boundaries and a lexicon, so names, addresses and grouped card numbers work on pure scans and embedded images.
- English names: all-caps, title + name, reverse order (Last, First), accented/Latin-extended letters, apostrophe/hyphen surnames, initial + surname, particle surnames and cross-line names; Chinese names after English role words are detected too.
- Fewer false positives: job titles, departments, contract terms and receipt/seal words are stopped; 20 contract phrases are no longer masked as names.
- Numbers/IDs/cards: passport numbers, MRZ, driver-license and bank-account labels, toll-free/international phones, spaced SSN fallback; test-card low-entropy filter removed, Amex 4-6-5 groups and 15-19 digit Luhn checks added so cards are no longer only tail-masked.
- Addresses: US/CA/UK/AU postcodes, P.O. Box, Suite/Building/Floor continuations, state abbreviation without ZIP, label-driven full capture and cross-line continuations.
- Embedded-image OCR: on mixed pages the image region is OCRed at default and 1.8x and the better result is picked, fixing garbled business-card text; standalone all-caps name lines next to a job title are also masked.
- English organizations ending in Inc./LLC/Ltd/Corp/Corporation/Company are masked as company.

## 2. Fixed: Android parity

- Android text-layer rules mirror all the above English rules, cross-line name merging, cross-line English address continuation and test-card handling; NameScanTest adds 4 English cases.

## 3. Version numbering

- Multiple P0 fixes; per the rule since 1.4.12.10 advance two digits: 1.4.12.13 → 1.4.12.15.

## 4. Deferred

- Strong perspective/large-angle photos, two-column scans, handwritten notes, low-confidence hints UI; physically overlapped OCR glyphs cannot be restored.

## 5. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1215.0), Linux AppImage, Android APK and WinGet manifests are aligned to 1.4.12.15.

---

# 1.4.12.13（2026-12-19）

**中文** | [English](#141213)

更新级别：建议（安卓端补齐桌面端三项文字层规则）

> **一句话**：安卓端补齐医疗落款、对话称呼与票据印章行降噪三项文字层规则，与 Windows/Linux 端一致。

## 1. 修复：安卓端文字层三项规则同步

- **医疗落款**：`主治医师`/`主任医师`/`住院医师`/`医师`/`医生`/`护士`/`科主任`/`主任` 后的姓名，冒号被吃掉连写时也能识别。
- **对话称呼**：`某姓名，你/您/请/麻烦/帮…` 这类当面称呼，按姓氏表从逗号向左取姓名；单字粘在姓名前时取右对齐真名。
- **票据/印章行降噪**：专用章、盖章、银行、回单、发票、收据、医院、公司等票据公文/印章/表头行，不再接受无标签两字叙述姓名，消除印章与表头文字被误判成人名。

## 2. 说明：版本号

- 普通日常小修（仅补齐安卓端三项规则），按规则进一位：1.4.12.12 → 1.4.12.13。

## 3. 说明：尚未覆盖（已记待办）

- 强透视/大角度斜拍、双栏扫描列切分、手写批注区；低置信度提示/疑似名单界面尚未做。

## 4. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1213.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.13。

---

<a id="141213"></a>
## English

**English** | [中文](#141213)

> **In one line**: Sync three Android text-layer rules with desktop: medical signatures, chat vocatives and receipt/seal noise guards.

## 1. Fixed: Android text-layer rules synced with Windows/Linux

- Medical signatures: names after 主治医师/主任医师/住院医师/医师/医生/护士/科主任/主任 are detected even when the colon is missing.
- Chat vocatives: a name directly before "，你/您/请/麻烦/帮" is extracted leftward by surname table, skipping a glued single avatar character.
- Receipt/seal/header lines (专用章/盖章/银行/回单/发票/收据/医院/公司 etc.) reject unlabeled two-character prose names.

## 2. Version numbering

- Routine patch (Android rule sync only); per the rule advance one digit: 1.4.12.12 → 1.4.12.13.

## 3. Deferred

- Strong perspective/large-angle photos, two-column scan layout, handwritten notes, low-confidence hints UI.

## 4. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1213.0), Linux AppImage, Android APK and WinGet manifests are aligned to 1.4.12.13.

---

# 1.4.12.12（2026-12-19）

**中文** | [English](#141212)

更新级别：建议（修复内嵌证件图/聊天截图/底纹证件 OCR 漏检 + 规则补漏与降噪）

> **一句话**：修好内嵌证件图、彩色聊天截图与底纹低清证件的 OCR 漏检，补聊天称呼与医疗落款、票据降噪，安卓同步三项文字层规则。

## 1. 修复：OCR 预处理与版面（Windows + Linux）

- **带色底纹/彩色页面**：淡蓝证件底纹、黄底低清翻拍、彩色聊天气泡、内嵌浅蓝证件图等「带色像素占全图一定比例」的页面，先把亮色底纹/防伪网格/水印漂白再检测识别；普通白纸扫描件保持原路径不变。此前这类页面检测框粘成一块、号码只认半截或整页 0 框，现在整行恢复正常。
- **阴影/斜拍照片**：有光照渐变的页面改用宽分位判动态范围，不再把已经够黑的拍照页整页拉爆。
- **同页内嵌大图**：修正图片区域矩形与页面矩形求交时的类型不匹配（异常被吞），有文字层页面里的大尺寸内嵌证件图/扫描图现在确实会单独 OCR，与文字层取并集。
- **长号码/邮箱/住址余量**：邮箱并入长号码右侧余量；住址右侧单独补 0.62 字高，补住被裁掉的末字「号」。

## 2. 修复：规则补漏与降噪（Windows + Linux）

- **聊天称呼**：姓名后紧跟「，你/您/请/麻烦/帮」时按对话称呼取名；头像单字粘在姓名前时取右对齐的真名。
- **医疗落款**：`主治医师`/`主任医师`/`住院医师`/`医师`/`医生`/`护士`/`科主任`/`主任` 后面的姓名即使冒号被 OCR 吃掉也能识别。
- **住址后缀兜底**：排除「住院/住房/住宿」等词与带冒号的职务行，不再把「住院医师：某甲」当成住址尾段。
- **票据/印章噪声**：专用章、盖章、银行、回单、发票、收据、医院、公司等票据公文/印章/表头行里，不再接受无标签的两字叙述姓名，消除印章与表头文字被误判成人名。

## 3. 修复：安卓端文字层三项

- 复姓折行：上一行以复姓收尾、下一行以名开头时合并为完整姓名，并撤掉本行残缺复姓。
- 粘连号码：表格里「手机号（带分隔符）+ 证件号」无空格粘连时先拆出手机号。
- 联系电话标签折行：行尾标签/前段数字与下一行数字拼接后两段同遮。

## 4. 说明：版本号

- 本次属多枚 P0 隐私泄漏修复（内嵌证件图整张露出、彩色截图、底纹证件等），按自 1.4.12.10 起的规则从小数点后进两位：1.4.12.10 → 1.4.12.12。

## 5. 说明：尚未覆盖（已记待办）

- 强透视/大角度斜拍、双栏扫描列切分、手写批注区；低置信度提示/疑似名单界面尚未做。

## 6. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1212.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.12。

---

<a id="141212"></a>
## English

**English** | [中文](#141212)

> **In one line**: Fix OCR misses on embedded ID images, colorful chat screenshots and tinted low-DPI scans; add chat/medical name rules and receipt-noise guards, and sync three text-layer rules to Android.

## 1. Fixed: OCR preprocessing and layout (Windows + Linux)

- Tinted or colorful pages (blue-tinted ID backgrounds, yellow low-DPI photos, colored chat bubbles, embedded light-blue ID images) now whiten bright background tints, security grids and watermarks before detection; plain white scans keep the existing path.
- Shadowed/tilted photos with uneven lighting use a wide percentile range to decide contrast normalization, so already-dark text is no longer blown out.
- Embedded large images on text-layer pages: image rectangles are wrapped into the project Rect type before intersecting the page rectangle; the exception that was swallowed previously is gone, so the image region is actually OCR'd and merged with text-layer results.
- Right-side margins: email joins the long-number margin; addresses get a right margin of 0.62 line height so a clipped final character is covered.

## 2. Fixed: rule gaps and false-positive guards (Windows + Linux)

- Chat vocatives: a name followed by "，你/您/请/麻烦/帮" is taken as a name; a single avatar character glued before the name is skipped by taking the right-aligned true name.
- Medical signatures: names after 主治医师/主任医师/住院医师/医师/医生/护士/科主任/主任 are detected even when OCR drops the colon.
- Address suffix fallback excludes words like 住院/住房/住宿 and role lines with colons, so a doctor signature line is not treated as an address tail.
- Receipt/seal/header noise: unlabeled two-character prose names are rejected on lines containing 专用章/盖章/银行/回单/发票/收据/医院/有限/公司/委员会/转账/存根, removing seal and header OCR false positives.

## 3. Fixed: Android text-layer items

- Compound-surname line wrap merges into one name and removes the partial surname fragment from that line.
- Glued table cells: a phone number with separators followed directly by an ID number is split out first.
- Wrapped phone labels: a label or leading digit at line end is joined with the next line's digits and both segments are masked.

## 4. Version numbering

- This batch fixes multiple P0 privacy leaks (embedded ID image, colorful screenshot, tinted ID scans); per the rule from 1.4.12.10 the last number advances two digits: 1.4.12.10 → 1.4.12.12.

## 5. Deferred

- Strong perspective/large-angle photos, two-column scan layout and handwritten notes; low-confidence hints list UI.

## 6. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1212.0), Linux AppImage, Android APK and WinGet manifests are aligned to 1.4.12.12.

---

# 1.4.12.10（2026-12-19）

**中文** | [English](#141210)

更新级别：建议（修复核包 P0/P1 误判与漏检 + 桌面端批量汇总可点击切换）

> **一句话**：修好企业名误遮正文、`到庭`句式与并列姓名漏检、占位姓名整名打码，补内嵌证件图 OCR 与表格粘连号码，桌面批量汇总可点选切换。

## 1. 修复：复核包 Rev8 的 P0/P1（Windows + Linux + 安卓）

- **企业名规则**：机构名主体禁止包含动词/正文词（遵守、应当、规定、员工等）与嵌套公司字样，「公司员工应遵守公司制度」不再整段被当企业名遮掉；「某某科技有限公司」这类占位前缀机构名重新识别。
- **「到庭」句式**：`原告某甲到庭。`、`原告某甲出庭。` 等真人名紧贴到/出庭的句式恢复命中；姓名尾字截断后再剥一层尾随虚词/动词，不再把「某甲到」当整名丢弃。
- **并列姓名**：顿号枚举不再要求前面不是汉字，「甲方某甲、某乙、某丙共同签订」与「某甲、某乙、某丙到庭」全部命中；两字简名（姓氏 + 数字名）在枚举里放行。
- **占位姓名**：`赵某`、`张某某`、`李某某` 一律整名打码（`nameKeep=0`），不再只遮「某」或「某某」；替换/占位符整段替换。
- **签名误报**：`签字盖章手续完备` 不再被当成姓名「盖章手」。

## 2. 修复：第三轮真实文档挑战的可落地项（Windows + Linux + 安卓）

- **同页文字层 + 内嵌图片双通道**：有文字层的页面里若内嵌大尺寸扫描图/证件图，按图片区域单独 OCR 并与文字层结果取并集（文字层与图片分别检测）。
- **表格粘连号码**：无空格粘连的「手机号（带分隔符）+ 身份证号」先拆出手机号，身份证号再走长串拆分，不再只遮后半截。
- **联系电话跨行**：`联系电话：`/`联系电话：1` 在行尾、号码在下一行开头时，按标签兜底跨行拼接成手机号遮罩（两段都盖）。
- **长号码右侧余量**：OCR 手机号/座机/证件号/银行卡号的右边界余量加到 0.82 字高，减轻末位数字露在框外。
- **复姓折行**：上一行以复姓收尾、下一行以名开头时合并为完整姓名，第二行名用字遮罩，首行残缺复姓单条不重复打码。
- **词表与标签**：角色词补「职工」；编号标签补「体检号/体检编号/检查编号/检验编号/化验单号」（按门诊/体检类编号打码）。

## 3. 修复：桌面端批量导入汇总条可点击切换（Windows + Linux）

- 批量汇总条每一份（已识别成功的）都可点击切换：按 docId 取回该份识别结果并停在那一份，可逐份勾选、修改、导出。
- 批量结束后载入最后一份的可编辑识别结果（不再只打开最后一份导出的成品 PDF）；当前项高亮，鼠标悬停提示「点击切换到这一份」。
- 新增服务端 `/api/doc` 按 docId 取回文档；失效时提示重新导入。安卓端「本批 N 份」列表沿用 1.4.12.9 实现。

## 4. 说明：版本号规则（自 1.4.12.10 起）

- 从 1.4.12.10 开始编号；遇到共性大问题或非常严重的 bug，小数点后可一次进两位（如 10→12）；普通日常小修进一位。

## 5. 说明：尚未覆盖（已记待办）

- 强透视/阴影/低清翻拍、彩色聊天截图打码框错位、双栏扫描件 OCR 列切分与复杂证件底纹仍属 OCR 版面项，本轮未改。

## 6. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1210.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.10。

---

<a id="141210"></a>
## English

**English** | [中文](#141210)

> **In one line**: Fix over-masked company text, court-appearance and list-name misses, mask placeholders wholly, OCR embedded ID images and glued table numbers, and let the desktop batch strip switch files.

## 1. Fixed: Rev8 P0/P1 items (Windows + Linux + Android)

- Organization-name rules reject sentence/verb words (遵守/应当/规定/员工…) and nested company words, so a policy sentence is no longer masked as a company; placeholder-prefixed names like 某某科技有限公司 are detected again.
- Names directly followed by 到庭/出庭 are detected again; after truncating an over-long candidate, trailing function/verb characters are stripped once more.
- Enumerated names work after role words and in two-character numeral names (某甲、某乙、某丙).
- Placeholders such as 赵某/张某某/李某某 are masked wholly (nameKeep=0).
- 「签字盖章手续完备」 is no longer reported as a name.

## 2. Fixed: Round-3 real-document items (Windows + Linux + Android)

- Pages with a text layer plus a large embedded scan/ID image run OCR on the image region separately and merge results with the text layer.
- Glued table cells (phone with separators + ID number) are split so the phone is masked as a phone and the ID number separately.
- Phone labels at line end continue to the next line's digits and mask both segments; OCR long numbers get a wider right margin to cover a cut-off last digit.
- Compound-surname line breaks merge into one name and mask the given-name part on the second line.
- Role list adds 职工; medical-label list adds 体检号/体检编号 etc.

## 3. Fixed: desktop batch summary becomes clickable (Windows + Linux)

- Each successful item in the batch strip can be clicked to switch to that document's editable result, re-select/edit/export individually.
- The batch ends on the last document's editable result; active item highlighted, new `/api/doc` endpoint returns a stored document by docId.

## 4. Version numbering rule (from 1.4.12.10)

- Numbering starts at 1.4.12.10; major common bugs may advance two digits (10→12), ordinary fixes advance one.

## 5. Deferred

- Perspective/shadow/low-DPI photos, colorful chat screenshots and two-column scan layout issues remain OCR-layout follow-ups.

## 6. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1210.0), Linux AppImage, Android APK and WinGet manifests are aligned to 1.4.12.10.

---

# 1.4.12.9（2026-12-19）

**中文** | [English](#14129)

更新级别：小修（安卓端批量导入新增「本批 N 份」列表，可逐份切换与导出）

> **一句话**：安卓批量导入后显示「本批 N 份」列表，点哪份切哪份并停在该份，可逐份导出。

## 1. 修复：安卓批量导入后无法切回前几份（仅安卓）

- 批量识别完成后保留完整本批列表：文件名 + 状态（✓ 命中处数 / ✕ 失败 / 待识别），当前项高亮，可横向滑动。
- 点任意已识别项切回该份并停在那一份（不再自动跳走），可单独勾选、修改、按页导出和保存。
- 自动推进只在批量识别过程中发生；切换、单文件导入、恢复草稿、返回首页会停止或清空本批状态，不会把旧批次带进新文档。
- 失败的一份留在列表里可点选重试；批量完成提示改为「可在本批列表里点选切换」。

## 2. 说明：本轮范围（仅安卓端）

- Windows / Linux 桌面端（exe、MSIX、AppImage、WinGet 为同一程序）批量导入是自动逐份识别并导出、带汇总条，本轮未改。

## 3. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1209.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.9。

---

<a id="14129"></a>
## English

**English** | [中文](#14129)

> **In one line**: Android batch import now keeps a "Batch of N" list — tap any file to switch back and export it individually.

## 1. Fixed: Android batch import could not return to earlier files (Android only)

- After the batch scan, the full list stays on screen: file name + status (✓ count / ✕ failed / pending), current item highlighted, horizontally scrollable.
- Tap any scanned item to switch back and stay on that file (no auto-advance), so it can be edited, exported page by page and saved on its own.
- Auto-advance only happens during the batch scan itself; switching, single-file import, draft restore and going home stop or clear the batch so an old batch never leaks into a new document.
- Failed items stay in the list and can be tapped to retry; the batch-done toast now points to the batch list.

## 2. Scope

- Windows / Linux desktop (exe, MSIX, AppImage and WinGet ship the same program) already scans and exports every file in a batch with a summary strip; unchanged in this release.

## 3. Five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1209.0), Linux AppImage, Android APK and WinGet manifests are aligned to 1.4.12.9.

---

# 1.4.12.8（2026-12-19）

**中文** | [English](#14128)

更新级别：建议（修姓名框右扩吞字、占位姓名与误判、编号/车牌/并列姓名漏检）

> **一句话**：姓名框右边界只取姓名自身字符框，补齐占位姓名识别并拦截「到庭」误判，修掉跨行标签误拼、字母前缀就医编号、车牌语境与并列末位姓名漏检。

## 1. 修复：姓名框向右多吃 1~2 个字（Windows + Linux + 安卓）

- 删除 `e+4` 连续汉字吞并循环与 `3.2 字宽` 魔数封顶（两端同时删），并去掉律师跨行框的 `+0.35/+0.18` 字宽外推。
- 右边界只来自姓名自身字符包围盒（`spanRect` / `_span_rect`）；OCR 仅在末字框宽 < 行内中位字宽 × 0.8 时补到「末字 x0 + 中位字宽」，硬上限 = 下一字框 x0。
- 文字层 / OCR 共用同一套边界函数（Python `_name_boundary_rect` / 安卓 `nameRect`），识别与同名扩散同源；文字层与 OCR 两条路径均补回归。
- 预览高亮与导出矩形同源：同一 rect，不会预览一套、导出另一套。

## 2. 修复：占位姓名漏检与「到庭」误判（Windows + Linux + 安卓）

- 「X某某」「赵某」「某某某」按占位姓名识别；整串「某」无真实姓氏可留，整段打码（`nameKeep=0`）。
- 「到庭」不再被角色词/标签路径当成人名：非姓氏首字的 OCR 兜底仅限扫描件行，首字为高频虚词/动词时拒收。

## 3. 修复：极端场景二轮 4 条漏检/误判（Windows + Linux + 安卓）

- 跨行合并：上一行行尾已是「标签 + 姓名」或下一行以「申请人/承办人/出租方/患者姓名…：」开头时不再合并，消除标签首字被误拼。
- 门诊号 / 住院号 / 病案号：编号值放宽为 1~3 位字母前缀 + 数字或字母数字混合（如 `MZ…`、`BA-…`），纯数字照旧。
- 车牌语境补「车牌号 / 号牌」。
- 并列姓名末位先剥「同/共/正」等尾随动词，顿号枚举最后一人不再漏检。

## 4. 说明：已知限制（下一轮处理）

- 双栏扫描件 OCR 对长邮箱/手机号的个别字符误读，以及双栏折行地址右栏的纵向承接，属 OCR 版面与输出复核项，本轮未改，已记入待办。

## 5. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1208.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.8。

---

<a id="14128"></a>
## English

**English** | [中文](#14128)

> **In one line**: Name boxes end at the name glyphs; placeholder names are masked, 「到庭」 is not flagged, and cross-line/medical-ID/plate/list misses are fixed.

## 1. Fixed: name box eating 1-2 extra characters to the right (Windows + Linux + Android)

- Removed the `e+4` consecutive-Han swallow loop and the `3.2` character-width cap on both platforms, plus the `+0.35/+0.18` width extrapolation on lawyer cross-line boxes.
- The right edge comes only from the name's own glyph boxes (`spanRect`); OCR widens the last glyph only when its box is narrower than 0.8x the line's median glyph width, capped hard at the next glyph's left edge.
- Text and OCR share one boundary function (Python `_name_boundary_rect` / Android `nameRect`), used by both detection and name spreading; regressions cover both paths.
- Preview highlight and export use the same rect.

## 2. Fixed: placeholder names missed and 「到庭」 misflagged (Windows + Linux + Android)

- Placeholder names such as "surname + 某某", "surname + 某" and "某某某" are now detected; all-某 placeholders are masked as a whole.
- 「到庭」 is no longer treated as a name: the non-surname OCR fallback is limited to scanned lines and rejects leading function/verb characters.

## 3. Fixed: four misses/false positives from the extreme-scenario round (Windows + Linux + Android)

- Cross-line merging is skipped when the previous line ends with a label + name or the next line starts with a field label (applicant, carrier, lessor, patient name, etc.).
- Outpatient / inpatient / medical-record numbers accept a 1-3 letter prefix plus digits or mixed letters/digits (e.g. `MZ…`, `BA-…`); plain digits still work.
- Plate context adds "车牌号 / 号牌".
- The last name in a comma-separated list strips trailing verbs like 同/共/正 before validation.

## 4. Notes: known limitations (next round)

- OCR misreading a few characters in long emails/phones on two-column scans, and vertical address continuation in the right column of two-column layouts, are deferred and tracked as follow-ups.

## 5. Notes: five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1208.0), Linux AppImage, Android APK and WinGet manifests are aligned to 1.4.12.8.

---

# 1.4.12.7（2026-12-19）

**中文** | [English](#14127)

更新级别：建议（修误判、补企业名称识别与替换、补齐交互与姓氏三级范围）

> **一句话**：新增企业名称识别与中性/占位符替换，修掉普通词与跨行姓名碎片误判，补齐安卓导出返回/进度/全屏撤销/效果预览和姓氏三级范围。

## 1. 新增：企业名称识别与替换（Windows + Linux + 安卓）

- 识别有限公司、有限责任/股份/集团/分公司/事务所/合作社等企业名称；排除「本公司/该公司/公司制度」等普通名词；整体命中不拆碎片。
- 替换中性假名 `A公司/B集团/C分公司`，占位符 `〔企01〕`；同一企业跨文档一致；默认先问并建议打码；替换栏/弹窗补三模式定义说明。

## 2. 修复：普通法律词与跨行姓名碎片误判（Windows + Linux + 安卓）

- 扩充常见法律/事务词表，弱语境末字虚词拒收，正则路径统一过护栏。
- 跨行姓名合并上一行末姓与下一行名用字，不再拆出半截姓名；支持「姓某名」三字姓名；去掉安卓姓名框 0.18 字宽右扩。
- 云端 4 份误判样本 0 误判，姓名规则 55/55。

## 3. 修复：安卓导出/进度/全屏/效果预览

- 完成弹窗改为「继续编辑 / 返回主界面」并询问是否保留草稿；进度显示「第 N/M 份 · 文件名 · 第 x/y 页」；全屏补撤销/恢复；新增「查看效果」真实渲染预览。

## 4. 修复：姓氏三级范围与叙述姓名矩形

- 姓氏打码支持本页/本文档/全局三级（本页 > 本文档 > 全局）；安卓叙述姓名补 `rectFull`；关于/README/FAQ 维护节奏文案更新。

## 5. 说明：五渠道同步

- Windows 便携 exe、微软商店 MSIX（1.4.1207.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.7。

---

<a id="14127"></a>
## English

**English** | [中文](#14127)

> **In one line**: Adds company-name detection and neutral/placeholder aliases, fixes common-word and cross-line name false positives, and adds Android export/return, richer progress, fullscreen undo/redo, effect preview and three-level surname scopes.

## 1. New: company-name detection and replacement (Windows + Linux + Android)

- Detects common Chinese company names including branches, groups and firms, excluding generic phrases such as "this company" or "company rules"; names are captured whole.
- Neutral aliases: `A公司 / B集团 / C分公司`; placeholders: `〔企01〕…`, consistent across documents; included in "ask before masking" with a recommended-mask prompt; replacement UI explains all three modes.

## 2. Fixed: common legal words and cross-line name fragments (Windows + Linux + Android)

- Expanded legal/common word tables, weak-context function-word tail rejection, and context guard on regex entry points.
- Cross-line names merge the surname at line end with given-name characters on the next line; supports three-character "surname + 某 + given" names; removed Android's extra 0.18-character width overshoot.
- Four cloud false-positive samples now produce 0 hits; name rules 55/55.

## 3. Fixed: Android export, progress, fullscreen and effect preview

- Done dialog offers Keep editing / Back to Home and asks whether to save a draft; progress shows file N/M, filename and page x/y; fullscreen adds undo/redo; new Preview renders the current page through the export pipeline.

## 4. Fixed: three-level surname scope and narrative name boxes

- Surname masking supports page/document/global scopes with page > document > global priority; Android narrative names now carry `rectFull`; maintenance wording updated.

## 5. Notes: five channels

- Windows portable exe, Microsoft Store MSIX (1.4.1207.0), Linux AppImage, Android APK and WinGet manifests are all at 1.4.12.7.

# 1.4.12.6（2026-12-17）

**中文** | [English](#14126)

更新级别：建议（修复替换按钮无反馈、替换文字被压缩变小、普通词误判为姓名）

> **一句话**：修掉统一替换/占位符在“打码”状态下点了没反应、状态与结果不一致、替换文字被压进单字宽度且字号变小，以及路线/时间/平台词被误当成姓名替换的问题；五渠道统一为 1.4.12.6。

## 1. 修复：点「替换 / 占位符」按钮没反应、状态不一致（Windows + Linux + 安卓）

- 打码状态下切到「替换」「占位符」会立刻刷新按钮高亮、清单里的替换值与「已切换到…」提示；首次切换先问范围，确认后一起生效，点取消保持原样。
- 切换模式或增删自定义规则时保留当前页码与勾选，不再跳回第 1 页；上次的「仅本页 / 只这一个」范围不会残留到下一次替换。
- 中性词与占位符分别缓存编号，切模式不再返回上一模式的旧值；重启后仍按已保存的模式与自定义映射工作。
- 安卓端按钮状态、冷启动账本与设置页的「姓氏也打码」同步生效。

## 2. 修复：关键词替换只盖住半截、文字被压缩且字号变小（Windows + Linux + 安卓）

- 姓名遮罩框默认只盖名字；替换改为按整段原文取框，完整替换整个关键词，不再只换末字或把新词塞进一个字宽。
- 替换文字沿用原文文字层字号与基线，只有占位符这类更长的文本才按比例缩到框内；导出与预览同一口径。
- 安卓端改为整词框按原字号绘制，不再从上限一路缩到最小字号。

## 3. 修复：路线地名、时间词、平台/公司名被误判为姓名（Windows + Linux + 安卓）

- 姓名候选增加上下文护栏：两侧为破折号/箭头/斜杠、后接行政区划或机构后缀、前缀落在常用词/停用词表的，不当成姓名。
- 常用词表补充旅行、交通、时间类词条，两端逐词一致；扩散与疑似路径同样过护栏，不再跨页扩散。
- 复核样本复跑：路线报告误判由十余处降为 0，真姓名样本结果不变；安卓新增回归用例。

## 4. 修复：把「姓氏是否打码」交给用户控制并保留两个入口（Windows + 安卓）

- 工具栏保留「姓氏也打码」开关，设置弹窗新增同名选项，两处与偏好同步；切换立即换框，不重新识别。
- 恢复默认设置同步恢复「只遮名字、保留姓氏」并刷新预览与清单。
- 新增回归用例覆盖分模式账本、自定义优先于预设、删除自定义回到原编号。

## 5. 说明：跨端同步与五个渠道一起更新

- 桌面端：姓名规则 52/52、误伤长文 0 命中、端到端自检全过、两端规则文本一致。
- 安卓端：单元测试全部通过，正式包编译通过。
- Windows 便携 exe、微软商店 MSIX（1.4.1206.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.6。

## 安装前请先看

首次使用，或不确定正文是否可能被遮盖，请先读安装与使用须知：
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## 下载文件

- Windows 便携版：PDFPrivacyMasker-1.4.12.6.exe
- Windows 商店包：PDFPrivacyMasker_1.4.1206.0_x64.msix
- Linux：PDFPrivacyMasker-1.4.12.6-x86_64.AppImage
- Android：PDFPrivacyMasker-1.4.12.6-arm64.apk

---

<a id="14126"></a>
## English

**English** | [中文](#14126)

> **In one line**: Fixes replace/placeholder buttons doing nothing in mask mode, replacement text squeezed into one character with a smaller font, and route/time/platform words being mistaken for names; all five channels are now 1.4.12.6.

## 1. Fixed: replace/placeholder buttons had no response or feedback (Windows/Linux/Android)

- Switching from mask mode to Replace or Placeholder now updates the active chip, list values and a confirmation toast immediately; the first switch still asks for scope and cancelling leaves everything unchanged.
- Switching modes or editing custom rules keeps the current page and selection, and an old "this page / just this one" scope no longer leaks into the next replacement.
- Neutral aliases and placeholders keep separate numbering per mode, so switching modes never returns cached values from the other; saved mode and custom mappings apply at startup.
- Android keeps chip state, cold-start ledger and the Settings surname option in sync.

## 2. Fixed: keyword replacement covered half the word and shrank the font (Windows/Linux/Android)

- Name boxes cover only the given name by default; replacement now uses the full original span, so the entire keyword is replaced without squeezing new text into one character width.
- Replacement text follows the original span font size and baseline, shrinking only for longer placeholders; preview and export use the same rules.
- Android draws on the full-word box at the original size instead of shrinking to the minimum.

## 3. Fixed: route place names, time words and platform/company words replaced as names (Windows/Linux/Android)

- Name candidates pass a context guard: dashes/arrows/slashes on both sides, administrative or organisation suffixes, and common-word/stop-word prefixes are rejected.
- Common-word tables gain travel, transport and time entries, kept identical across platforms; spread and suspect paths use the same guard.
- The reviewed route document drops to 0 false hits while genuine names stay unchanged; Android regression cases were added.

## 4. Fixed: user-controlled surname masking with two entry points (Windows + Android)

- The toolbar keeps a "Mask surname too" toggle and Settings gains the same option, both synced with the preference and swapping boxes immediately.
- Restoring defaults restores "given name only" and refreshes preview and list.
- New regression tests cover per-mode books, custom-overrides-preset and returning to the original number after removing a custom rule.

## 5. Notes: cross-platform parity and all five channels

- Desktop: name rules 52/52, false-positive long-text 0 hits, end-to-end self-check passes, rule parity text check passes.
- Android: all unit tests pass, release build succeeds.
- Windows portable exe, Microsoft Store MSIX (1.4.1206.0), Linux AppImage, Android APK and WinGet manifests are all at 1.4.12.6.

## Before you install

If this is your first run, or you are unsure whether body text might be covered, please read the install and usage notes first:
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## Downloads

- Windows portable: PDFPrivacyMasker-1.4.12.6.exe
- Windows Store package: PDFPrivacyMasker_1.4.1206.0_x64.msix
- Linux: PDFPrivacyMasker-1.4.12.6-x86_64.AppImage
- Android: PDFPrivacyMasker-1.4.12.6-arm64.apk

# 1.4.12.5（2026-12-17）

**中文** | [English](#14125)

更新级别：建议（新增四种打码效果与英文识别；修掉「按月」误遮，更新说明支持图片）

> **一句话**：新增像素/模糊/擦色/圆点四种打码效果与英文姓名、电话、SSN、地址识别，更新说明可显示图片、安卓安装提示可不再提醒，并修掉「按月」误遮。

## 1. 新增：四种打码效果（Windows + Linux + 安卓）

- 工具栏「打码效果」可选 **像素（默认）/ 模糊 / 擦色 / 圆点**，四种都是不可逆直改像素。
- 预览、单页导出、合并 PDF、安卓导出与批量导出全部沿用所选效果，设置会记住。
- 图标按「像素错位方块 / 模糊同心圆 / 擦色斜向笔画 / 圆点大小错落」自绘，选中项有高亮边框。

## 2. 新增：英文姓名与英文格式识别（Windows + Linux + 安卓）

- 修复英文文本被抽成无空格长串的问题（相邻词被粘成一个 token），英文规则可按词边界工作。
- 英文姓名：先剥称谓（Mr./Mrs./Dr./Prof./Hon./Sen./Gov./Lt./Col./Rev./Sgt. 等）再认；常用词（May/Will/Mark/Bill/Grace/Hope 等）不误伤；至少两个大写词（可夹 `J.` 缩写）才配对；支持带撇号、前缀、连字符的复合姓与双名写法；机构后缀（Inc./LLP/Ltd./Co. 等）不遮。
- 英文号码：电话（括号区号、`+1` 前缀或 `XXX-XXX-XXXX`）、SSN `XXX-XX-XXXX`、驾照号（州缩写-字母数字）、美国街道地址（门牌 + 街名 + 可选公寓 + 州缩写 + 5 位邮编）。
- 英文分组银行卡（4-4-4-4 且 3~6 开头）即使过不了 Luhn 也整串遮盖。
- 复核样本实测：英文陷阱文档 80 行里真名 31 条全中、常用词与纯合同对照组 0 误伤；英文协议页英文姓名、电话、SSN、驾照号、地址、银行卡与中文虚词姓名同页全中。

## 3. 修复：「甲方按月向乙方支付」的「按月」被当成姓名

- 虚词 + 常见名词组合表扩到 50 词（按月/次月/当月/每月/每年/法庭/文书/案卷/款项等），Windows 与安卓词表逐词同步；复跑劳务合同样本，该条消失、其余条目不变。

## 4. 新增：更新说明里的图片 / 动图

- Windows / Linux 更新弹窗与安卓更新说明会显示正文里的图片与 GIF（仅 http/https 链接，单条最多 6 张）；加载失败显示占位提示与 Release 页面入口，不吐源码。
- 更新说明的纯文字摘要、分页与「问我要不要更新」逻辑保持不变。

## 5. 新增：安卓安装提示可设「不再提醒」

- 更新弹窗底部的侧载校验说明重写为国内手机系统实际会遇到的路径，并加「不再提醒」按钮；随时可在设置页重新打开。
- 设置页新增「更新弹窗的安装提示」勾选项。

## 6. 说明：关于窗口与识别范围

- Windows/Linux 与安卓「关于」新增「版权与贡献」「识别不准反馈」说明：反馈三行模板、脱敏要求、GitHub/Gitee 渠道、程序内没有表单也不会发送文件。
- 明确写出：个人姓名、电话、证件/银行卡号、邮箱、出生日期、地址自动识别；**机构名不自动识别**，需要时请手动框选。

## 7. 说明：跨端同步与五个渠道一起更新

- 安卓端补齐邮箱边界与 TLD、岗位词与字号姓名、拉丁字符空格恢复；重新生成跨端基准 37 条，安卓单测全过、规则一致性脚本通过。
- 桌面端：姓名规则 52/52、误伤回归 0 命中、端到端自检全过。
- Windows 便携 exe、微软商店 MSIX（1.4.1205.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.5。

## 安装前请先看

首次使用，或不确定正文是否可能被遮盖，请先读安装与使用须知：
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## 下载文件

- Windows 便携版：PDFPrivacyMasker-1.4.12.5.exe
- Windows 商店包：PDFPrivacyMasker_1.4.1205.0_x64.msix
- Linux：PDFPrivacyMasker-1.4.12.5-x86_64.AppImage
- Android：PDFPrivacyMasker-1.4.12.5-arm64.apk

---

<a id="14125"></a>
## English

**English** | [中文](#14125)


> **In one line**: Adds four mask styles, English name/phone/SSN/address detection, images in update notes, and fixes a false mask.

## 1. New: four mask styles (Windows/Linux/Android)

- Toolbar "Mask style" offers **pixel (default) / blur / smear / dots**; all four irreversibly change pixels.
- Preview, single-page export, merged PDF, Android export and batch export all follow the chosen style, remembered in settings.

## 2. New: English names and formats (Windows/Linux/Android)

- Fixed English text being extracted without spaces (adjacent words glued into one token), so word-boundary rules work.
- Titles (Mr./Mrs./Dr./Prof./Hon./Sen./Gov./Lt./Col./Rev./Sgt. etc.) are stripped first; common words (May/Will/Mark/Bill/Grace/Hope etc.) are excluded; at least two capitalised words (optional `J.` initial) are paired; compound surnames with apostrophes, prefixes or hyphens and hyphenated double given names are supported; organisation suffixes (Inc./LLP/Ltd./Co. etc.) are rejected.
- English numbers: phone (parenthesised area code, `+1` prefix or `XXX-XXX-XXXX`), SSN `XXX-XX-XXXX`, driver licence (state code - letters/digits), US street addresses (number + street + optional unit + state code + 5-digit ZIP).
- Grouped bank cards (4-4-4-4, starting 3-6) are masked even when a sample fails Luhn.
- On the review sample: all 31 real names in the 80-line English trap document were caught with 0 false positives on the common-word and pure-contract control groups.

## 3. Fixed: common Chinese term wrongly masked as a name

- The function-word + common-noun table now has 50 entries (按月/次月/当月/每月/法庭/文书 etc.), mirrored in Android; rerun of the labour-contract sample drops the false entry and keeps all others.

## 4. New: images and GIFs in update notes

- Windows/Linux update dialogs and Android update notes render images and GIFs (http/https only, up to 6 per entry); failures show a placeholder and a Release-page hint.

## 5. New: hide-forever option for the Android sideload hint

- The sideload hint in the update dialog is rewritten for real-world Chinese ROM paths and gains a "Don't show again" button; can be re-enabled in Settings.

## 6. Notes: about window and detection scope

- Windows/Linux and Android About now include copyright & contribution lines and recognition-feedback guidance (three-line template, redaction rules, GitHub/Gitee, no in-app form, never uploads).
- Scope is stated explicitly: personal names, phones, ID/bank cards, emails, dates of birth and addresses are detected automatically; **organisation names are not** — draw a box manually when needed.

## 7. Notes: cross-platform parity and all five channels

- Android now mirrors email boundaries and TLD, role-word names and Latin space recovery; the cross-platform golden baseline was regenerated (37 entries) and Android unit tests pass.
- Desktop: name rules 52/52, false-positive regression 0 hits, end-to-end self-check passes.
- Windows portable exe, Microsoft Store MSIX (1.4.1205.0), Linux AppImage, Android APK and WinGet manifests are all at 1.4.12.5.

## Before you install

If this is your first run, or you are unsure whether body text might be covered, please read the install and usage notes first:
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## Downloads

- Windows portable: PDFPrivacyMasker-1.4.12.5.exe
- Windows Store package: PDFPrivacyMasker_1.4.1205.0_x64.msix
- Linux: PDFPrivacyMasker-1.4.12.5-x86_64.AppImage
- Android: PDFPrivacyMasker-1.4.12.5-arm64.apk

# 1.4.12.4（2026-12-16）

**中文** | [English](#english)

更新级别：建议（图片型/扫描件遮盖更准，生僻、繁体、黏连姓名不再漏，误伤更少）

> **一句话**：修掉图片型与扫描件遮罩错位、表格大片色块，补齐生僻、繁体、连续、间隔号、竖排姓名与跨行邮箱，去掉「成语」误伤。

## 1. 修复：图片型与扫描件遮罩错位、表格大片色块

- 近纯白纸面叠加浅灰噪点的页面不再被对比度拉伸放大成满屏假笔画——倾斜扫描件整页漂移的主因。
- OCR 行框的最小高度改为按本页行高中位数封顶，本来就贴合文字的框不再被撑高压到邻行。
- 表格图里贯穿整列的竖线与异常高的段落不再被当成一行文字，遮罩回到每个单元格，不再涂成大片色块。
- 墨迹带只采纳正常行高范围，倾斜、低质扫描的灰块不再偏高跨行。

## 2. 修复：生僻姓、复姓与繁体姓名

- 单姓表补到 349 个（含常见繁体姓写法），复姓表补到 64 个（含繁体写法）；生僻姓与复姓不再整名漏打，也不会只遮半个名字。
- 名用字表补入常用取名用字与繁体名用字，缺字导致的漏遮明显减少。

## 3. 修复：连续姓名串、空格与间隔号姓名

- 「甲姓名乙姓名丙姓名」这种姓名紧挨姓名的句子，逐个切出并遮盖。
- 新增间隔号姓名（少数民族音译名整名遮盖）与字间夹空格的姓名。
- 角色词与姓名之间夹着 OCR 乱码符号也能接上；OCR 把姓氏认成普通字时，强标签/角色上下文仍按姓名处理。

## 4. 修复：常用词误伤

- 停用词表补入「成语、成长、成绩」等 21 个姓氏开头的常用词，副标题里的「成语」不再被当成姓名。

## 5. 修复：竖排/旋转行的遮盖范围与出生日期

- 竖排与旋转 90° 的行按字符框并集遮盖，不再套用横排向右铺的规则，不再多吞冒号与相邻字。
- 新增「YYYY年M月出生」「出生年月：YYYY年M月」两种只写到月份的出生日期写法。

## 6. 修复：跨行邮箱与页眉误删

- 「本地名@」折到下一行「域名.后缀」的邮箱合并为一条并跨行遮盖。
- 抹除文字层前把删除框收缩到不碰邻行字符，页眉姓名遮罩不再把下一行标题开头删掉；可见的马赛克块位置不变。

## 7. 修复：混字号行的姓名框

- 文字层不再套用 OCR 的字距纠偏，混字号行不再连姓遮盖或吞掉后随的逗号与性别字。

## 8. 说明：五个渠道一起更新

Windows 便携 exe、微软商店 MSIX（1.4.1204.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.4。安卓端 Tables.kt / Detector.kt 同步词表与判定，两端规则文本一致；姓名规则 52/52、误伤回归 0 命中、桌面自检全部通过，安卓单测 167/165 全过。英文姓名与英文格式规则留待后续单独处理。

## 安装前请先看

首次使用，或不确定正文是否可能被遮盖，请先读安装与使用须知：
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## 下载文件

- Windows 便携版：PDFPrivacyMasker-1.4.12.4.exe
- Windows 商店包：PDFPrivacyMasker_1.4.1204.0_x64.msix
- Linux：PDFPrivacyMasker-1.4.12.4-x86_64.AppImage
- Android：PDFPrivacyMasker-1.4.12.4-arm64.apk

---

<a id="14124"></a>
## English

**English** | [中文](#14124)


> **In one line**: Fixes mask misalignment on images and scans, rare and traditional names, chained and vertical names, wrapped emails, and word false positives.

## 1. Fixed: misaligned masks on image-only and scanned pages, and huge blocks on table images

- Near-white pages with faint noise are no longer contrast-stretched into fake strokes, the main cause of whole-page drift on skewed scans.
- The minimum OCR line height is now capped by the page's median line height, so boxes that already fit the text are not inflated over adjacent lines.
- Table grid lines and abnormally tall segments are no longer treated as text lines, so masks fall back to each cell instead of painting a large block.
- Ink bands only accept normal line heights, so masks on skewed or low-quality scans stay on the right row.

## 2. Fixed: rare surnames, compound surnames and traditional Chinese names

- The single-surname list now has 349 entries and the compound-surname list 64, including common traditional forms; such names are no longer missed or half-masked.
- The given-name character set gains common naming characters and traditional forms.

## 3. Fixed: chained names, spaced names and middle-dot names

- Adjacent names such as "name A name B name C" are now split and masked one by one.
- Middle-dot names (transliterated ethnic-minority names masked whole) and names with spaces between characters are recognised.
- Context rules tolerate OCR noise symbols between a role word and a name, and treat a strong label or role context as a name even if OCR turned the surname into an ordinary character.

## 4. Fixed: common words wrongly masked

- Twenty-one common words starting with a surname character are added to the stop list, so a subtitle word is no longer masked as a name.

## 5. Fixed: mask extent and birth dates on vertical/rotated lines

- Vertical and 90-degree rotated lines are masked by the union of character boxes instead of the horizontal rightward rule, no longer swallowing colons or neighbouring characters.
- Birth dates written as "YYYY month" or "birth month: YYYY month" are now recognised.

## 6. Fixed: wrapped emails and header masks erasing the next line

- An email split as "local@" + "domain.tld" on the next line is merged and masked across both lines.
- Before erasing the text layer the redaction box is shrunk away from characters centred outside it, so a header mask no longer deletes the start of the following title; visible mosaic blocks stay where they were.

## 7. Fixed: name boxes on mixed font-size lines

- Text-layer lines no longer use OCR character-gap correction, so mixed-size lines no longer mask the surname or swallow the trailing comma and gender word.

## 8. Notes: all five channels together

Windows portable exe, Microsoft Store MSIX (1.4.1204.0), Linux AppImage, Android APK and the WinGet manifests are all at 1.4.12.4. Android Tables.kt / Detector.kt mirror the word lists and checks. Name rules 52/52, false-positive regression 0 hits, cross-platform rule parity and desktop self-check all pass; Android unit tests 167/165 pass. English name and format rules are left for a separate follow-up.

## Before you install

If this is your first run, or you are unsure whether body text might be covered, please read the install and usage notes first:
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## Downloads

- Windows portable: PDFPrivacyMasker-1.4.12.4.exe
- Windows Store package: PDFPrivacyMasker_1.4.1204.0_x64.msix
- Linux: PDFPrivacyMasker-1.4.12.4-x86_64.AppImage
- Android: PDFPrivacyMasker-1.4.12.4-arm64.apk

# 1.4.12.3（2026-12-15）

**中文** | [English](#14123)

更新级别：建议（修掉文字层多处过宽遮盖与漏打，识别结果更准）

> **一句话**：修掉文字层姓名框吞后文、号码框过宽、整句误判成邮箱、跨行地址断开等问题，并补上漏打姓名。

## 1. 修复：文字层姓名框不再吞掉后文

文字层里每个字符都是完整的，旧逻辑却按 OCR 行那样向右多吞几个字，把「某某等三人」里的「等三」一起糊掉。现在只有 OCR 行保留补边，文字层按真实字符框遮盖；身份证号、银行卡号、手机号在文字层也不再左右各多扩半个字高，不会压到相邻标点。

## 2. 修复：整句不再被误判成邮箱

邮箱规则加上左右边界、长度上限与常见顶级域白名单，长句中恰好带 @ 的片段不会再被整段遮住，正常邮箱照常识别。

## 3. 修复：同一人全篇命中一致，虚词与岗位后的姓名不再漏打

补充「受让人 / 转让人 / 受让方 / 转让方 / 出让方」等角色词，放宽已确认姓名在全篇再次出现时的左右边界；补齐左边界虚词「为、把、及」等、右边界虚词与常用名用字；补充「工作人员、负责人、承办人、主办人、协办人、人员」等岗位词与「为 / 是」句式，并支持「某某建材」「某某石材」这类字号里的姓名。

## 4. 修复：长号码首位不再漏遮，号码不再整串误判

修复长数字串合并残段时沿用旧起点、导致首位被切掉的缺陷；17 位执业证号、18 位身份证号整串优先，不再被切成半截手机号或改判成银行卡。出生日期支持 M/D/YYYY；文字层也启用地址跨行承接；地址前的「住 / 住所地 / 其户籍地」等多层前缀循环剥离。

## 5. 修复：字段行不再被当成表头

含冒号的字段行不再参与表头列判定，避免该列下方正文里的普通词被误认成姓名。安卓端 Tables.kt 同步词表与角色正则，两端规则文本保持一致。

## 6. 说明：五个渠道一起更新

Windows 便携 exe、微软商店 MSIX（1.4.1203.0）、Linux AppImage、Android APK、WinGet 清单统一为 1.4.12.3。本次只修改中文识别规则，英文姓名与英文格式规则留待后续单独处理。姓名规则 52/52、误伤回归 0 命中、两端规则文本一致、桌面自检全部通过。

## 安装前请先看

首次使用，或不确定正文是否可能被遮盖，请先读安装与使用须知：
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## 下载文件

- Windows 便携版：PDFPrivacyMasker-1.4.12.3.exe
- Windows 商店包：PDFPrivacyMasker_1.4.1203.0_x64.msix
- Linux：PDFPrivacyMasker-1.4.12.3-x86_64.AppImage
- Android：PDFPrivacyMasker-1.4.12.3-arm64.apk

---

<a id="14123"></a>
## English

**English** | [中文](#14123)


> **In one line**: Fixes text-layer name boxes eating following text, over-wide number boxes, sentence-as-email false positives, split addresses, and missed names.

## 1. Fixed: text-layer name boxes no longer swallow following text

In the text layer every character is complete, but the old logic extended the box to the right as if it were an OCR line, erasing characters such as the last two of a three-person phrase. Only OCR lines keep the padding now; the text layer masks the real character box. Text-layer ID card, bank card and mobile numbers also no longer pad half a character height on each side.

## 2. Fixed: long sentences are no longer misread as emails

The email rule now has left/right boundaries, a length cap and a common TLD allow-list, so a long sentence containing @ is not masked as a whole; real email addresses still match.

## 3. Fixed: consistent hits for the same person, and names after function words

Added role words for assignee and transferor, relaxed boundary checks when a confirmed name appears again elsewhere, added missing left-boundary function words and common given-name characters, added job-title words and the "为 / 是" pattern, and names inside sole-trader names such as a building-materials shop are now recognised.

## 4. Fixed: long numbers keep their first digit

Fixed fragment merging using a stale start offset that cut the first digit. 17-digit licence numbers and 18-digit ID numbers are claimed as a whole instead of becoming half phone numbers or bank cards. Birth dates accept M/D/YYYY; the text layer continues addresses across lines; stacked prefixes such as its registered address are stripped before masking.

## 5. Fixed: field lines are no longer treated as table headers

Lines containing a colon are skipped when detecting header columns, so ordinary words below are not misread as names. The Android Tables.kt file now mirrors the word lists and role regex, keeping both platforms in parity.

## 6. Notes: all five channels together

Windows portable exe, Microsoft Store MSIX (1.4.1203.0), Linux AppImage, Android APK and the WinGet manifests are all at 1.4.12.3. This release changes Chinese rules only; English name and format rules are left for a separate follow-up. Name rules 52/52, false-positive regression 0 hits, cross-platform rule parity and desktop self-check all pass.

## Before you install

If this is your first run, or you are unsure whether body text might be covered, please read the install and usage notes first:
https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md

## Downloads

- Windows portable: PDFPrivacyMasker-1.4.12.3.exe
- Windows Store package: PDFPrivacyMasker_1.4.1203.0_x64.msix
- Linux: PDFPrivacyMasker-1.4.12.3-x86_64.AppImage
- Android: PDFPrivacyMasker-1.4.12.3-arm64.apk

---

# 1.4.12.2（2026-12-14）

**中文** | [English](#14122)

更新级别：建议（修掉 1.4.12.1 新引入的误伤，并补上律师落款姓名）

> **一句话**：修掉「申请人于 2026 年」里的「于」被当成人名打码的误伤，补上律师函落款
> 「某某 律师」认不出的姓名，号码被切碎成伪条目也一并合并成整串。

## 修复

- **「于」被当成人名打码（1.4.12.1 新引入）**：角色词后只剩一个姓、且紧跟数字时，程序会
  按「名字被 OCR 吞掉」补遮。公文里「申请人于 2026 年 10 月 12 日」正好是这个形状，
  结果介词「于」被糊掉、灰块还压住年份首字。现在单字是公文虚词、或紧跟四位年份时不补遮；
  真正的漏打（「代理人孙 YN-2026-…」）照旧补。
- **律师落款姓名认不出**：落款写「某某 律师」时前面没有「本所」，旧规则整条不认；
  扫描件还把「王」认成「年」。现在裸「X 律师」句式也会命中，页尾签名区不再靠旁边号码框顺带盖住。
- **号码被切碎成伪条目**：一串长号码里只认出其中 11 位手机号形态时，剩下的碎片会单独成条，
  结果清单里会冒出「身份证号 743」「手机号 1xx…」这类假条目，命中数跟着虚高。
  现在碎片并回紧邻的那一条，框取并集、文本恢复成整串，覆盖范围只增不减。

## 说明

- **五个渠道统一 1.4.12.2**：Windows 便携 exe、微软商店 MSIX（`1.4.1202.0`）、Linux AppImage、
  Android APK、WinGet 清单；两端规则文本与识别行为同步，安卓单元测试全过。
- **仍存在的边界**：扫描件行距极紧时，OCR 会把相邻两行并成一个检测框，单个姓名补遮的灰块
  可能竖着跨两行（字的下半截被盖、上半截仍可读）。这是行切分问题，不是规则问题，留待单独处理。

---

<a id="14122"></a>
## English

**English** | [中文](#14122)

Update level: recommended (fixes a false positive introduced in 1.4.12.1, plus signature names)

> **In one line**: stops masking the preposition "于" in dates, recognises lawyer signature names, and merges number fragments into one entry.

## Fixed

- **A date preposition was being masked (introduced in 1.4.12.1)**: when a role word is followed by a
  single surname and then digits, the app assumed OCR had swallowed the given name and patched a block
  over it. "申请人于 2026 年 10 月 12 日" has exactly that shape, so the preposition was erased and the
  block also covered the first digit of the year. Now a function word or a following four-digit year
  cancels the patch, while genuine cases (e.g. a name swallowed into "孙 YN-2026-…") are still covered.
- **Lawyer signature names were missed**: a line like "某某 律师" has no "本所" prefix, so the older
  rule skipped it entirely — and scans often read 王 as 年. Bare "X 律师" lines now match, so the
  signature block no longer depends on neighbouring number boxes for coverage.
- **Long numbers were split into fake entries**: when only an 11-digit window of a longer number looked
  like a mobile number, the leftover digits became separate entries such as "ID card 743". Fragments are
  now merged back into the adjacent entry, with the box taking the union and the text restored to the
  whole number.

## Notes

- **All five channels are at 1.4.12.2**: Windows portable exe, Microsoft Store MSIX (`1.4.1202.0`),
  Linux AppImage, Android APK and the WinGet manifests. Rule text and behaviour match across platforms.
- **Known limit**: on tightly spaced scans OCR can merge two adjacent text lines into one detection box,
  so a single-name patch may span two lines vertically. That is a line-segmentation issue, not a rule
  issue, and is left for a separate change.

---

# 1.4.12.1（2026-12-13）

**中文** | [English](#14121)

更新级别：建议（补齐五渠道一致性，功能行为不变）

> **一句话**：这一次不加新功能，只把 1.4.12.0 的「统一替换」在五个渠道上真正做齐：
> 安卓补上首次替换的范围询问，桌面与安卓都能自己决定「是否记住本次选择」，
> WinGet 清单从 1.4.11.10 一次性纳入每版同步，版本号与商店包也不再各说各话。

## 修复

- **安卓补上替换范围询问**：切到「替换 / 占位符」时，第一次会问「全部 / 仅本页 / 只这一个」，
  不再悄悄按「全部」执行；范围没选之前不会改模式，点取消就保持原样。
- **「记住本次选择」可选**：桌面与安卓的首次询问都增加勾选项。勾上以后不再问；
  不勾就下次继续问。此前桌面是强制记住，安卓则完全没有这一步。
- **WinGet 纳入每版同步**：四个清单此前一直停在 1.4.11.10，版本、下载链接、SHA256 全是旧的。
  现在由 `dev/stamp_assets.py` 与站点、scoop 一起同步，`dev/check_five_channels.py` 发版前逐项核对。
- **`version_info.txt` 的 `prodvers` 修正**：此前长期停在 1.4.11.10，文件版本却显示 1.4.12.0。
  杀毒软件与 WinGet 读的是 `prodvers`，这次四处一起对齐。

## 说明

- **五个渠道统一 1.4.12.1**：Windows 便携 exe、微软商店 MSIX（`1.4.1201.0`）、Linux AppImage、
  Android APK、WinGet 清单。以后每次改动都按五个渠道一起做，判据是 `dev/check_five_channels.py` 全绿。
- 姓名规则、两端规则一致性、桌面自检、安卓单元测试全部重跑通过。
- **已知边界不变**：识别类型里没有「机构 / 公司」，预设「某公司」与 `〔企01〕` 不会自动触发；
  机构替换仍请用自定义映射。

---

<a id="14121"></a>
## English

**English** | [中文](#14121)

Update level: recommended (five-channel consistency; no behaviour change beyond the fixes below)

> **In one line**: no new features this time — 1.4.12.0's consistent replacement is now genuinely complete
> across all five channels: Android asks for the replacement scope on first use, desktop and Android both let
> you decide whether to remember that choice, and the WinGet manifests are synced with every release instead of
> being left at 1.4.11.10.

## Fixed

- **Android now asks for the replacement scope**: the first switch to Replace / Placeholder asks
  All / This page / Just this one instead of silently applying to everything. The mode is not changed
  until you choose, and Cancel leaves everything as it was.
- **"Remember this choice" is optional**: both desktop and Android now offer the checkbox. Ticked, it
  stops asking; unticked, the next document asks again. Desktop previously always remembered, Android
  had no such step at all.
- **WinGet is now part of every release**: all four manifests had been stuck at 1.4.11.10 — old version,
  old installer URL, old SHA256. They are now synced by `dev/stamp_assets.py` together with the site and
  scoop, and `dev/check_five_channels.py` verifies all five channels before a release.
- **`prodvers` in `version_info.txt` corrected**: it had stayed at 1.4.11.10 while the file version showed
  1.4.12.0. Antivirus tools and WinGet read `prodvers`, so all four version fields are aligned now.

## Notes

- **All five channels are at 1.4.12.1**: Windows portable exe, Microsoft Store MSIX (`1.4.1201.0`),
  Linux AppImage, Android APK and the WinGet manifests. Every future change covers all five; the gate is
  `dev/check_five_channels.py`.
- Name rules, cross-platform rule parity, desktop self-check and Android unit tests were re-run and pass.
- **Known boundary unchanged**: there is no "organisation / company" detection type, so the built-in
  "某公司" preset and `〔企01〕` placeholders are never triggered automatically; use a custom mapping instead.

---

# 1.4.12.0（2026-12-13）

**中文** | [English](#14120)

更新级别：建议（功能性升级，四端同步）

> **一句话**：敏感信息不只有「涂黑」一种处理——这次加上「统一替换成中性文字」和「占位符化」，
> 还能一次导入多份 PDF 批量处理；同时补上不打码关键词、按类型询问、更新不再自动开浏览器这几处体验。

## 新增

- **统一替换**：把识别到的姓名换成中性文字，同一份文件里同一个名字永远是同一个假名（甲某、乙某、丙某…）。
  默认推荐直接可用，也可以自定义「原文 → 改成什么」。首次切换时会问一次「全部替换 / 仅本页替换 / 只替换这一个」。
  映射范围可选「仅本文档」或「全局」；选全局后，以后打开的每份文件都按同一张表替换。
- **占位符化**：把姓名换成 `〔人01〕`、`〔人02〕` 这类编号占位符。与统一替换同一套规则、同一套范围，
  导出后文字**可以选中、可以复制**，不是截图贴上去的。
- **批量导入多份 PDF**：一次选多份，逐份识别、逐份处理，最后给出汇总（成功几份、失败几份、共处理多少处）。
  多份文件共用同一本替换账本，所以同一个人在不同文件里拿到的是同一个假名，不会一份叫甲某、另一份又叫乙某。
- **不打码关键词**：可以输入「不想打码的词」（单位名、公开机构名），支持本文档 / 仅当页 / 全局三个范围。
  命中的条目在清单里标灰、默认不勾选。
- **按类型询问**：所有类型都可以设为「先问我」，不只年龄和性别；这两类排在设置面板最前面。
  询问时可选「全部打码 / 仅本页 / 先不打码」，并支持「记住这个选择」。

## 改进

- **检查更新不再自动打开浏览器**：以前发现新版本会直接开浏览器下载，现在只提示版本号，
  点了「去下载」才跳转；商店版会询问是否打开微软商店。
- **已下载的新版会自动替换旧版**：不再出现「下载一次多一份副本」，也不再出现「更新完仍提示更新」。
  旧版会自动备份到程序目录下的 `_old`。

## 说明

- 四端版本号统一 **1.4.12.0**：程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName` 四处对齐。
  商店包版本为 `1.4.1200.0`。
- 姓名规则 44 条、两端规则文本一致性、桌面自检、安卓 52 例单元测试全部通过。
- **已知边界**：识别类型里没有「机构 / 公司」一类，所以预设里的「某公司」和 `〔企01〕` 不会被自动触发；
  机构替换请用自定义映射（原文 → 改成什么）。

## English

**English** | [中文](#14120)

Update level: recommended (feature release, all four builds)

> **One line**: masking is no longer the only option — sensitive text can now be replaced with neutral
> pseudonyms or numbered placeholders, several PDFs can be processed in one batch, and the mask-free keyword
> list, per-type confirmation and non-intrusive update check round it out.

## Added

- **Consistent replacement**: recognised names are swapped for neutral aliases, and the same name always maps to
  the same alias within a document (Jia, Yi, Bing…). A recommended preset works out of the box, and you can supply
  your own "original → replacement" pairs. The first time you switch it on, it asks whether to apply to everything,
  this page only, or just this one item. Scope can be "this document" or "global"; global applies to every file you
  open afterwards.
- **Placeholders**: names become numbered placeholders such as `〔人01〕`. Same rules and same scopes as consistent
  replacement; the text in the exported PDF is **selectable and copyable**, not a pasted image.
- **Batch import**: pick several PDFs at once; each is scanned and processed, then a summary reports how many
  succeeded, how many failed and how many items were handled. All files share one alias ledger, so the same person
  gets the same alias in every file instead of being Jia in one and Yi in another.
- **Mask-free keywords**: enter words that should stay visible (company or public body names) with a scope of
  this document / this page only / global. Matches are greyed out and left unticked in the list.
- **Per-type confirmation**: every category can be set to "ask me first", not just age and gender — those two are
  listed first in settings. The prompt offers mask all / this page only / keep unmasked, and can be remembered.

## Improved

- **Update check no longer opens the browser by itself.** It only shows the new version number; the browser opens
  when you click through. The Store build asks whether to open the Microsoft Store instead.
- **A downloaded update now replaces the old build.** No more duplicate copies from repeated downloads, and no more
  "still says there is an update" after updating. The previous build is backed up to `_old` next to the program.

## Notes

- All four builds are at **1.4.12.0**: program `VERSION`, exe numeric and string versions, Android `versionName`.
  The Store package is `1.4.1200.0`.
- The 44 name-rule cases, cross-platform rule parity, desktop self-check and 52 Android unit tests all pass.
- **Known boundary**: there is no "organisation / company" category among the recognisers, so the preset
  "some company" and the `〔企01〕` placeholder are never produced automatically. Use a custom mapping for
  organisations (original → replacement).

# 1.4.11.10（2026-12-12）

**中文** | [English](#141110)

更新级别：建议（三处漏打修复 + Linux 包改为本机构建）

> **一句话**：补上表格单元格姓名只盖末字、页眉地址前段露出、扫描件「委托代理人某姓名」漏打这三处；Linux 安装包改成在这台电脑上用 WSL 构建，不再依赖 GitHub 云端出包。

## 修复

- **表格单元格里的姓名只盖住最后一个字**。表格字号小、又压着表格线时，识别层给每个字的框会比真实字宽宽将近一倍、相邻的框还互相重叠（例：姓 224~236、名 229~241，字距其实只有 7）。以前拿姓氏框的右沿当起点，等于从名字中间开始遮，名字前两个字整块露在外面。现在框宽明显大于字距时，按字距推算姓氏右边界，遮罩从姓氏与名字之间开始。
- **页眉地址前段露出**，如「地址：某省某市…」前八个字没被遮。根因不在地址规则，而在去重：页眉一行里同时有电话和邮编，电话号码先入库，整条地址与它重叠后被判成「重复」整段丢弃。现在住址只在「同为住址」时才判重，电话、邮编这类更窄的实体再重叠也不许把住址顶掉。
- **扫描件「当事人委托代理人某姓名」漏打**。复印件把姓名读成「某 + 一串英数字」时，只剩一个姓字，姓名规则要求 2~4 个汉字，整条判无效，姓名原样留在纸上。现在遇到「明确的自然人角色词 + 一个姓 + 紧跟英数字」时补一块矩形，盖住「这个姓 + 一个字宽」。正常姓名后面不会紧跟字母数字，所以不会误伤正文。

## 改进

- **Linux 安装包改为本机构建**。以前靠 GitHub Actions 出包，等云端排队、再从加速节点下载近 100 MB，网络一断就卡住。现在用本机 WSL 的 Ubuntu 22.04 打包，产物直接落在本机与发布目录，不依赖云端。

## 说明

- 三端版本号统一 **1.4.11.10**：程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName` 四处对齐。
- 姓名规则 44 条、刁难文档 4 全套 86 条（漏检 0 / 泄漏 0 / 误伤 0）、两端规则文本一致性、桌面自检全部通过。
- 复核包剩余的「商店版 / 工业版 / 通用版分别核对」仍需在实机与商店后台验证，本轮未做。

## English

**English** | [中文](#141110)

Update level: recommended (three leak fixes + local Linux build)

> **One line**: three leaks fixed — table cells that only covered a name's last character, the first characters of a header address left visible, and "agent: name" on scanned pages being skipped. The Linux package is now built locally on this machine with WSL instead of GitHub Actions.

## Fixes

- **Name in a table cell only had its last character covered.** In small table type sitting on ruled lines, the recogniser returns character boxes nearly twice the real glyph width and overlapping each other (surname 224–236, given name 229–241 while the real pitch is 7). Using the surname box's right edge as the start point began masking in the middle of the first name character, leaving the first two characters fully readable. When a box is clearly wider than the character pitch, the start point is now computed from the pitch instead.
- **The first characters of a header address stayed visible**, e.g. "Address: …" with its first eight characters unmasked. The address rule was fine; de-duplication was not: a header line also holds a phone number and a postcode, and the phone entry was stored first, so the whole address overlapped it and was discarded as a duplicate. Addresses are now only de-duplicated against other addresses.
- **"Authorised agent: name" was skipped on scanned pages.** When a photocopy turns the name into "surname + a run of letters and digits", only a single surname character survives, and the name rule requires 2–4 Han characters, so the entry is dropped and the name stays on the page. A rectangle covering "that surname + one character width" is now added when a clear personal-role word is followed by a single surname and then letters or digits. Real names are never followed by letters or digits, so body text is not affected.

## Improvements

- **The Linux package is built locally.** Previously it was produced by GitHub Actions: queueing in the cloud, then downloading nearly 100 MB through an acceleration node, which stalled whenever the network did. It is now built with the local WSL Ubuntu 22.04 and the artefact lands on this machine and in the release folder, with no cloud dependency.

# 1.4.11.9（2026-12-12）

**中文** | [English](#14119)

更新级别：建议（漏打修复 + 更新行为改进）


> **一句话**：补上律所公文里「指派本所某姓名律师」这种被换行切开的漏打；检查更新只报版本，不再自作主张替你打开浏览器下载。

## 修复

- **「指派本所 ○○○ 律师」跨行漏打**。律所公文里这句常常写成两行——上一行结尾是「…的委托，指派本」，下一行开头是「所某姓名律师，就贵司…」。「本所」被换行拆成「本」和「所」，单行看两边都不成立，姓名于是完整留在成品里。现在按「本行以残缺标签收尾 + 下行是『所 + 姓名 + 律师』」配对识别，正文与扫描件都覆盖。
- **单行写法也一并补齐**：「指派本所某姓名律师」「我所某姓名律师」「律所某姓名律师」这类名字在角色词前面的句式，以前只认「承办律师：X」，现在也能认。姓名仍要过姓氏表，「本所全体律师」「本所代理律师」不会被误判成人名。

## 改进

- **检查更新只查版本，不再自动打开浏览器**。以前启动时查到新版本会直接唤起浏览器去下载安装包，用户没点任何按钮就已经开始下载。现在只安静地报一个版本号，跳转与下载都要自己点「用浏览器下载最新版」。
- **商店版「前往 Microsoft Store」按钮可用了**。这个按钮走的是 `ms-windows-store://` 协议，以前被本地服务的链接白名单挡掉、点了没反应，现已放行该协议。
- **WinGet 清单跟上版本**：`dev/distribution/winget/` 四份清单的版本号与下载地址已更新到本版（此前停在 1.4.11.5）。

## 说明

- 三端版本号统一 **1.4.11.9**：程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName` 四处对齐。
- 刁难文档 4 全套 86 条、姓名规则 44 条、两端规则文本一致性、桌面自检全部通过；本轮改动未触及打码几何与类别判定。
- 已知待办（本轮未做，见交接记录）：表格单元格里姓名只盖末字、页眉地址前段可见（框起点偏差）；图片版「委托代理人某姓名」仍可能漏打。

## English

**English** | [中文](#14119)

Update level: recommended (missed-name fix + update behaviour)

> **One line**: names written as "assigned by this firm, lawyer X" that get split across two lines are now caught, and checking for updates no longer opens your browser to download anything on its own.

### Fixed
- **"Assigned by this firm, lawyer X" split across a line break was not masked.** Law-firm letters often wrap this sentence as `…entrusted, assigned by this` / `firm, lawyer X, regarding your…`. The label itself is torn in half, so either line alone matches nothing and the name stays fully readable in the output. The two halves are now paired, for both text-layer and scanned pages.
- **Single-line variants covered too**: "this firm assigns lawyer X", "our firm, lawyer X", "the firm, lawyer X" — patterns where the name comes *before* the role word — are recognised now as well. The name still has to pass the surname check, so "all lawyers of this firm" is not mistaken for a person.

### Improved
- **Update check now only reads the version.** Previously, finding a new release at startup would launch the browser and start downloading the installer without the user clicking anything. Now it just shows the version; jumping and downloading happen only after clicking "download the latest version in your browser".
- **The Store build's "Go to Microsoft Store" button works.** It uses the `ms-windows-store://` scheme, which the local link allow-list rejected, so the button did nothing; the scheme is now permitted.
- **WinGet manifests updated** to this version (they had been left at 1.4.11.5).

### Notes
- All platforms are at **1.4.11.9**: program `VERSION`, exe numeric version, exe string version and Android `versionName`.
- The 86-case hard-document suite, the 44 name-rule cases, the cross-platform rule parity check and the desktop self-check all pass; masking geometry and category decisions were not touched.
- Known issues left for a later round: in table cells only the last character of a name is covered, and the leading part of a header address stays visible (box start offset); on scanned pages "authorised agent, name X" can still be missed.

---

# 1.4.11.8（2026-12-12）

**中文** | [English](#14118)

更新级别：建议（姓氏可选打码）

> **一句话**：姓要不要一起糊，现在由你定——默认还是只遮名字、保留姓氏，想更彻底就在工作区勾一下「姓氏也打码」，三端同效、勾选状态记到下一次。

## 新增

- **「姓氏也打码」开关**（Windows / Android / Linux）。默认关：还是只遮名字、保留姓氏（`张某某` → `张██`）。勾上就连姓氏一起遮（`张某某` → `██`），同一份文件里立刻重画所有姓名的打码块，不重新识别、不重新 OCR，点一下就到。勾选状态会记住，以后打开新文件也按它来；不想要再点掉即可。
- 开关放在工作区工具栏（安卓在文件头上方），和「手动框选 / 橡皮擦」同一行，不用进设置里翻。

## 说明

- 三端版本号统一 **1.4.11.8**：程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName` 四处对齐。
- 刁难文档 4 全套 86 条、姓名规则 44 条、两端规则文本一致性、桌面自检 20 项全部通过。
- 这一版没有改识别规则：开与不开只影响遮罩的左右边界，命中数量完全一样。

## English

**English** | [中文](#14118)

Update level: recommended (optional surname masking)

> **One line**: whether the surname gets covered is now your call — the default is still to keep it and mask only the given name, and ticking one box in the working area makes it thorough, with the choice remembered for next time.

### Added
- **A "mask surname too" switch** (Windows / Android / Linux). Off by default: only the given name is covered, the surname stays readable (`张某某` → `张██`). Turn it on and the surname is covered as well (`张某某` → `██`); every name block in the open document is redrawn at once, with no re-detection and no re-OCR. The choice is remembered for the next document, and one more click turns it back off.
- The switch sits in the desktop toolbar and above the file header on Android, on the same row as the manual-box and eraser tools, so it is not buried in settings.

### Notes
- All three platforms are at **1.4.11.8**: program `VERSION`, exe numeric version, exe string version and Android `versionName`.
- The 86-case hard-document suite, the 44 name-rule cases, the cross-platform rule parity check and the 20-item desktop self-check all pass.
- No detection rules changed in this release: the switch only moves the mask boundary, so the number of hits stays exactly the same.

---

# 1.4.11.7（2026-12-12）

**中文** | [English](#14117)

更新级别：建议（新增门诊号/住院号/床号 + 类别开关 + 撤销恢复与重置）

> **一句话**：这一版把「哪一类要打、打错了怎么退回去」交给用户自己掌握——新增门诊号、住院号、床号三类识别，每一类都能单独开关；加了撤销、恢复和一个二次确认的「重置到初始状态」，还修掉了检验单上「谷草/谷丙」被误打掉一个字的问题。

## 新增

- **门诊号 / 住院号 / 床号**。医院单据上的这几串号配合姓名就足以定位到具体某个人，旧版完全不认。现在按「字段名 + 后面那段号码」识别，**不写死位数**（各家医院编码规则完全不同），冒号可有可无——扫描件最常丢的就是那个冒号。门诊号（含就诊号、挂号号）与住院号（含病案号、病历号）分成两类，结果清单里不会把住院号说成门诊号；床号支持 `12`、`12-3`、`A12` 这几种写法。三端同步实现。
- **每一类敏感信息一个独立开关**。识别结果上方新增一排类别开关，点一下就关掉/打开这一类，开关状态实时显示「已选/总数」。关掉**只对当前任务生效**；旁边有「记住」勾选框，勾上才会把这次关掉的类别带到下一份文件。
- **撤销 / 恢复**。桌面端在工具栏，安卓端在顶部按钮行，都带剩余步数。桌面端支持 `Ctrl+Z` / `Ctrl+Y`（`Ctrl+Shift+Z` 也可以），最多 120 步。勾选、取消、手动框选、橡皮擦都算一步。
- **重置到初始状态**。实体描边样式的按钮，文字直接写清后果，点下去先弹确认：重新勾选全部识别结果、清掉所有手动框和擦除、把类别开关全部打开——也就是回到「软件自动打码完成」的那一刻。
- **全屏查看按钮**。桌面端工具栏与安卓端按钮行各加一个「全屏」，点一下就把当前页铺满屏幕，不用再靠猜位置去点页面放大。桌面端 `Esc` 退出。
- **首次运行询问快捷方式**（Windows 打包版）。第一次打开时问一次要不要建桌面和开始菜单快捷方式，桌面项默认勾选；选过之后写进设置，**以后更新不再问**。

## 修复

- **检验报告里的「谷草/谷丙」被误打掉一个字**。因为「谷」在姓氏表、「草」在名用字表，叙述式姓名规则把整串当成了人名「谷草」，于是「草」被糊掉。现在两处一起挡：人名右侧紧跟斜杠的一律不认（斜杠两侧是并列项，人名后面几乎不会出现斜杠），并把检验项目里常见的「姓氏 + 名用字」组合（谷草、谷丙、总胆、间胆、高密、低密、白细、单核等）加进高频词排除表。
- **橡皮擦模式下轻点空白会撤销上一笔**。这个手势既难预料又容易误撤，还会顺带打开放大视图。已取消：撤销只走「撤销」按钮。

## 说明

- 三端版本号统一 **1.4.11.7**：程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName` 四处对齐。
- 刁难文档 4 全套 86 条、姓名规则 44 条、两端规则文本一致性全部通过。

## English

**English** | [中文](#14117)

Update level: recommended (outpatient / admission / bed numbers, per-category switches, undo and reset)

> **One line**: this release hands control of "what gets masked and how to take it back" to you — outpatient, admission and bed numbers are now detected, every category has its own switch, and there is undo, redo and a confirmed "reset to initial state".

### Added
- **Outpatient, admission and bed numbers.** These identifiers on hospital paperwork locate a specific person once combined with a name, and the previous version ignored them entirely. They are matched as "field label + the number after it", with **no fixed digit count** (every hospital encodes them differently) and with the colon optional, because a scan usually loses the colon first. Outpatient numbers (including visit and registration numbers) and admission numbers (including medical record numbers) are separate categories, so the list never calls an admission number an outpatient number. Bed numbers accept `12`, `12-3` and `A12`. Implemented on all three platforms.
- **One switch per sensitive category.** A row of category chips above the result list toggles a whole category on or off and shows "selected / total" live. Turning one off affects **the current task only**; a "Remember" checkbox next to it is what carries the choice to the next document.
- **Undo and redo.** In the desktop toolbar and in the Android button row, both showing how many steps are left. Desktop supports `Ctrl+Z` / `Ctrl+Y` (and `Ctrl+Shift+Z`), up to 120 steps. Checkbox changes, manual boxes and eraser strokes each count as one step.
- **Reset to the initial state.** A solid, clearly labelled button that states the consequences and asks for confirmation first: re-select every detected item, drop all manual boxes and eraser strokes, turn every category back on — the state right after automatic masking finished.
- **Full-screen button.** One on the desktop toolbar and one in the Android button row; a single press fills the screen with the current page instead of making you guess where to tap. `Esc` exits on desktop.
- **First-run shortcut prompt** (Windows build). The first launch asks once whether to create desktop and Start-menu shortcuts, desktop checked by default. The answer is stored, so **updates never ask again**.

### Fixed
- **A lab report item lost one character to a false positive.** Because the first character is a common surname and the second is a common given-name character, the prose name rule treated the whole item as a person named "谷草" and masked the second character. Two guards now stop it: a candidate immediately followed by a slash is never a name (a slash joins two parallel items), and common lab pairings built from a surname plus a given-name character (liver-enzyme and bilirubin abbreviations, lipid fractions and so on) are on the stop list.
- **Tapping blank space in eraser mode undid the last stroke.** That gesture was unpredictable and also opened the zoom view. It is gone: undo now only happens through the undo button.

### Notes
- All three platforms are at **1.4.11.7**: program `VERSION`, exe numeric version, exe string version and Android `versionName`.
- The 86-case hard-document suite, the 44 name-rule cases and the cross-platform rule parity check all pass.

---

# 1.4.11.6（2026-12-12）

**中文** | [English](#14116)

更新级别：建议（扫描件识别缺陷修复：行尾截断、邮箱符号误认、姓名漏打）

> **一句话**：这一版修的是「看着已经打码了，其实还有一段露在外面」这类最危险的情况——扫描件里被检测框切断的末位数字、把 `@` 认成 `o` 的邮箱、被动词连在一起而漏判的姓名，现在都补上了。

## 修复

- **行尾被切断的数字打不全**。检测头在长串数字上会提前收边，某 6 位邮编只被框到前 4 位，于是打码块也只盖住四位数，末尾两位原样留在页面上。旧做法是按字高比例补边，补 0.85 倍不够、补 2.6 倍会把相邻列整段吃进来——比例法注定是猜。现在改看几何：**裁剪到边界后，如果边界那一列还有墨迹，说明字被切断了**，就沿这一侧一直扩到墨迹真正断开处为止。判据必须有明确的断开处才动手，找不到断开处（整片扫描底纹）就按原框走，绝不做无根据的外扩。这条同样适用于行首被装订边切掉的情形。
- **邮箱 `@` 被认成 `o`、`l` 被认成 `1` 时整条漏打**。扫描件把某邮箱地址里的 `@` 被读成 `o`、`l` 被读成 `1`，严格的邮箱正则一条都不命中。现在增加一层骨架判断：只要整串符合「本地部分 + 域名 + 顶级域」的形状，即使分隔符是 `o`/`0` 也按邮箱打码。`photo.jpg`、`logo.png` 这类文件名不会被误判——域名段必须有合法的顶级域。
- **姓名被前后文连读而漏打**。叙述句里的姓名前面常是动词（「接受某先生」「由某先生签字」「举报人某某」），旧正则左侧是无边界的贪婪匹配，会把动词首字一起吞掉（「受某某」「由某某」），判定失败后整条静默跳过。现在改为**以右侧称谓/角色词为锚点、向左按姓氏表回取**；角色词表也补齐了投保人、受益人、监护人、举报人、投诉人、被害人、当事人、行政相对人等法律与行政文书常用称谓，并支持姓名后面紧跟全角括号的写法。
- **「时长」被误当姓名打码**。因为「时」在姓氏表、「长」在名用字表，正文里的「会议时长约两小时」会被判成姓「时」名「长」。现已加入高频词排除表（含「时辰」等同类词），真实两字姓名不受影响。

## 相关

- 三条修复在桌面端（Windows / Linux）与安卓端同步实现，规则文本一致性测试全绿。
- 新增回归用例：刁难文档 4 全套 86 条全部通过（漏检 0 / 泄漏 0 / 误伤 0）。

# 1.4.11.5（2026-12-08）

**中文** | [English](#14115)

更新级别：建议（新增邮编识别 + 擦除残留修复 + 三端翻页导航）

> **一句话**：以前**整条邮编根本不会被打码**——识别类型里就没有它，一张表单上那 6 位数字原样留在 PDF 里。这一版补上了；同时修掉了「橡皮擦擦过的地方预览还残留红框、导出却是干净的」这种前后不一致。

> 装之前请看 **[安装前须知](docs/before-install.md)**：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。这些事情不随版本变化，以后不再写进每次的更新说明。

## 新增

- **邮编识别**。旧版的识别类型里**没有邮编**，所以「邮政编码：100000」这类字段的 6 位数字一直留在导出文件上。现在只认**字段标签后面**的 6 位数字，且数字不能全同（`111111` 这类占位符跳过）——满页乱找 6 位数字会把金额、编号、日期片段一起打花，所以必须有标签才动手。桌面端与安卓端同步实现，规则文本一致性测试全绿。条目列表新增「邮编」类型，可单独勾选；打码保留前 2 位（`100000` → `10****`），核对时仍能辨认地址版本。
- **三端翻页导航**。左右边缘各一个大圆按钮，右下角操作区上方一组「上一页 / 页码 / 下一页」，页码实时更新，首末页按钮自动置灰；单页文档不显示。安卓端是顶部翻页条加左右大箭头，竖屏单手可及。

## 修复

- **橡皮擦擦过的地方，预览还残留红框/黑框**。擦除后导出是干净的，但预览仍画着边框，用户以为没擦掉。根因是预览没有跳过被擦除覆盖的条目，导出路径跳过了。现在预览按同一条擦除时间线判断，与导出同一份结果。
- **双击已擦除区域被当成「取消打码」**。界面显示已取消、导出却仍是擦除结果，状态对不上。该位置不再响应取消操作。

## 说明

- 三端版本号统一 **1.4.11.5**：程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName` 四处对齐。
- 上一版 1.4.11.0 的内容（按页导出、打码悬浮修复、导出命名）见那一版的说明，本版不重复。

## English

**English** | [中文](#14115)

Update level: recommended (postcode detection + eraser preview fix + page navigation)

> **One line**: postcodes were **never masked at all** — the type did not exist, so the six digits on a form stayed in the exported PDF. This release adds it, and fixes the case where erasing a mask left a red frame in the preview while the export was already clean.

> Before installing, read **[Before You Install](docs/before-install.md)**: why Android says "unverified developer", why it warns about third-party data collection, why Windows shows "Windows protected your PC", and the only network access this app performs. None of this changes between versions, so it is no longer repeated in every release.

### Added
- **Postcode detection.** The old type list had **no postcode**, so the six digits of a "Postcode: 100000" field stayed in the export. Six-digit numbers are now matched only **after a field label**, and all-identical digits (`111111`, an obvious placeholder) are skipped — hunting six-digit numbers across a page would ruin amounts, reference numbers and date fragments, so a label is required. Desktop and Android are implemented identically and the rule parity test is green. "Postcode" is a separate, toggleable entry type; the first two digits are kept (`100000` → `10****`) so the address version remains recognisable.
- **Page navigation on all three platforms.** Large circular buttons on the left and right edges, plus a "previous / page number / next" group above the bottom-right action area; the counter updates live and arrows grey out at the ends. Hidden for single-page documents. On Android it is a top bar plus large arrows, reachable one-handed.

### Fixed
- **Eraser left a frame behind in the preview.** The export was clean but the preview still drew a frame, so users could not tell the erase had worked. The preview did not skip entries covered by an eraser while the export path did. Both now share the same erase timeline.
- **Double-clicking an already-erased area was treated as "cancel this mask".** The UI showed it cancelled while the export still had the erase. That area no longer responds to cancel.

### Notes
- All three platforms are at **1.4.11.5**: program `VERSION`, exe numeric version, exe string version and Android `versionName`.
- The changes in 1.4.11.0 (page-by-page export, floating-mask fix, export naming) are documented in that release.

---

# 1.4.10.8（2026-12-06）

**中文** | [English](#14108)

更新级别：建议（版本号元数据修正，功能与 1.4.10.7 相同）

> **一句话**：1.4.10.7 的 exe 里，资源管理器显示的版本是 1.4.10.7，但**写进二进制的那份数值版号仍是 1.4.10.6**——winget、部分杀软和安装器按数值版号判断，会把新版当成旧版。这一版把数值版号补到 1.4.10.8，与显示版号、程序版本、安卓版本号完全对齐。

## 修复

- **exe 的数值版号落后一格**。`version_info.txt` 里 `filevers` / `prodvers` 停在 `1,4,10,6`，只有字符串形式的 `FileVersion` / `ProductVersion` 改成了 1.4.10.7。资源管理器读的是字符串，看不出来；winget 的清单校验、部分杀软与安装器的版本比较读的是数值，于是把 1.4.10.7 当成 1.4.10.6。现在四处（程序 `VERSION`、exe 数值版号、exe 字符串版号、安卓 `versionName`）统一到 1.4.10.8。
- **历史版本安装包全部回填**（GitHub 公开仓库）。从 `v1.3.0` 起 31 个版本、102 个附件重新补齐，之前只有最后三个版本带真实安装包。老版本用户在应用里点「检查更新」时，依赖的是发布列表里真实存在的 apk 附件，缺包会让更新链路走不下去。

## 说明

- 安卓端只有版本号变化，识别与打码逻辑与 1.4.10.7 完全一致；两端规则一致性测试照旧全绿。
- 1.4.10.7 的功能改动见上一版说明，本版不再重复。

## English

**English** | [中文](#14108)

Update level: recommended (version metadata fix; behaviour identical to 1.4.10.7)

> **One line**: the 1.4.10.7 executable reported 1.4.10.7 in Explorer, but the **numeric version stamped into the binary was still 1.4.10.6** — winget, some antivirus engines and installers compare the numeric value and treat the new build as the old one. This release aligns every version field at 1.4.10.8.

### Fixed
- **Numeric version of the executable lagged one release behind.** `filevers` / `prodvers` in `version_info.txt` stayed at `1,4,10,6` while only the string `FileVersion` / `ProductVersion` were bumped. Explorer reads the string, so nothing looked wrong; winget manifest checks and some installers read the numbers and saw 1.4.10.6. All four places (program `VERSION`, numeric exe version, string exe version, Android `versionName`) are now 1.4.10.8.
- **All historical installers restored** in the public GitHub repository: 31 releases and 102 assets back to `v1.3.0`, where only the last three versions previously carried real installers. The in-app "check for updates" path resolves the newest release that actually has an APK asset, so missing assets break updates for older installs.

### Notes
- Android changes are version-number only; detection and masking logic is identical to 1.4.10.7, and the cross-platform rule parity test stays green.
- Feature changes from 1.4.10.7 are documented in that release's notes.

---

# 1.4.10.7（2026-12-06）

**中文** | [English](#14107)

更新级别：建议（打码覆盖率的系统性修复，含 1.4.10.6 未发版的全部改动）

> **一句话**：以前的马赛克是「照 OCR 框画」，而 OCR 框普遍只圈住字的中段，字顶字底露在马赛克外面，人眼顺着残留笔画就能把名字补出来。这一版改成按像素量出实际墨迹、按行对齐，并把马赛克块加大到无法还原字形结构。

## 修复

- **字顶、字底露在马赛克外面**。检测框系统性「贴着字顶、掐着字底」，照框画块就会出现「名字上三分之一露出来」。现在每块都在框上下多取 0.85 倍字高的范围，用 Otsu 自适应阈值量出墨迹边界，再按墨迹画块。阈值随纸色自适应，泛黄纸、偏灰传真件、拍照件同样适用。
- **同一行相邻两块之间横着一道白缝**。一条地址被 OCR 切成前后两段时，各算各的上下界，扫描行一倾斜就差出 3~7 pt，缝里正好是下一段字的下半截。现在同一视觉行的块统一上下边界。
- **马赛克块太细，人眼仍能拼出笔画**。块边长从 0.42 倍字高提到 0.75 倍（每个汉字只剩 1~2 块），并把块内灰度向区域均色再压平一层，字形结构不复存在。
- **左右外扩会切掉相邻的字**。实测某个日期字段末尾的「生」字被相邻打码块的边缘切成半截，半个字印在马赛克边上反而更好认。左右不再外扩，只保留上 16% / 下 12% 的竖向补偿（用于抵消检测框的字底偏差）。
- **出生日期整条漏打**。扫描件把四位年份认少一位时，年份校验失败，整条日期不打。出生语境改用 2~4 位年份的宽松匹配；普通文书日期仍按严格四位。
- **整段标签被 OCR 认错时姓名漏打**。新增结构锚点：靠右侧「，男，1975年」「，公民身份证号码：」这类极少认错的结构向左反推姓名，并支持行尾「…员：姓名」被吃成单字残片的情况。
- **长号码首尾露在外面**。身份证号、银行卡号、电话在矩形左右各留 0.45 倍字高，号码两侧通常只有冒号、逗号、空白，不会盖到正文。

## 改进

- **两端同构**：安卓端同步了马赛克块尺寸（0.75 倍字高）、压平系数（0.42）与上下不对称外扩；OCR 分支的字符框上补偿从 12% 调到 16%，与桌面端一致。
- **跨样本验证**：不针对单个样本调参。在 8 份版式各不相同的样本（倾斜扫描页、多人多页表单、拍照件、纯英文件、盲测集）上比对「块外边缘是否露字」，新版相比旧版露字减少、未增加过盖；对齐与墨迹测量在刁难文档 25 上把露字块从 30 处降到 19 处。
- **回归全过**：自检 91 项、姓名规则 44/44、地址折行 12/12、盲测 54/54、两端规则文本一致。

## 1.4.10.6 未发版内容（一并发布）

- 导出时按页内进度推进，长文档不再看起来卡死。
- 预览图改用 JPEG，大页面滚动明显更顺。
- 跨行住址、跨行出生日期的配对移出 OCR 分支，有文字层的页面同样生效。
- 安卓端「先擦除、后手动框选」按操作顺序叠加，新框不会被旧擦除抹掉。

## English

**English** | [中文](#14107)

Update level: recommended (systematic fix to mask coverage, includes everything unreleased in 1.4.10.6)

> **One line**: masks used to be drawn on the OCR box, and OCR boxes only cover the middle of a glyph, leaving the top and bottom of every character outside the mosaic. This release measures the actual ink, aligns masks per line, and enlarges the mosaic block so the glyph structure is gone.

### Fixed

- **Character tops and bottoms leaked outside the mask.** Detection boxes sit high and cut low; masks are now measured against the actual ink (Otsu threshold on a band around the box), so pale, faxed and photographed pages all work.
- **A white seam between two blocks on the same line.** Adjacent segments of one line are now aligned to a single band.
- **Blocks were too fine — stroke direction was still readable.** Block edge raised from 0.42 to 0.75 of the glyph height, with an extra flattening pass.
- **Horizontal padding was cutting neighbouring characters in half.** Horizontal padding removed; only vertical compensation stays (16% up, 12% down).
- **Birth dates were skipped entirely** when OCR drops a digit from a four-digit year; birth context now accepts 2–4 digit years.
- **Names were missed when the whole label was misread.** Structural anchors (`, male, 1975`, `, ID number:`, trailing `role: name`) recover the name from the right-hand side.
- **Long numbers exposed their first/last digits**; ID, bank card and phone rects now extend 0.45 glyph height on both sides.

### Improved

- **Android parity**: block size, flattening factor and asymmetric vertical padding match the desktop build.
- **Cross-sample validation**: eight documents of different layouts (skewed scans, multi-person forms, photos, English text, blind set). Leaking blocks dropped from 30 to 19 on the hardest sample, with no new over-coverage.
- **Regressions**: self-check 91, name rules 44/44, address wrapping 12/12, blind test 54/54, rule parity check all pass.

---

# 1.4.10.5（2026-12-05）

**中文** | [English](#14105)

更新级别：建议（在 1.4.10.4 的基础上把姓名判据改成结构化的三层，堵住剩余误判）

> **一句话**：1.4.10.4 用黑名单挡住了「陈述」「回避」，这一版把判据改成三层结构——角色词、虚词从根上不再能借「首字是姓氏」混进来，同时生僻名、单名一个不漏。

## 修复

- **「首字是姓氏」不再等于「是姓名」**。新增两层约束：以「人/员/者/比/个/位/份/项」结尾的一律不是姓名；以「方/长/会/局/所/行/委/办」等结尾的三字及以上也不是。于是「付款人」「申报人」「董事长」「施工方」「合格率」这类词不必逐个列举就能挡住。
- **带标签但没有值的句子整串被打**。「申请人申请回避」看着有标签、其实没有值，旧规则按强标签放宽了姓氏校验，把「申请回」当成名字。现在只有标签后面真的跟着冒号或逗号才算强上下文。
- **「某先生与某女士」后半段识别错位**。称谓正则没有左边界，第二次匹配会从「生」开始，把「生与某女士」当成姓名。现在首字排除「生/士/先/女/与/和/及/跟」。
- **称谓被多打一个字**。「某先生」「某女士」会把「先」「士」一起圈进去；现在先剥掉先生/女士/同学/老师/同志/经理/总监/主任/科长/处长/律师再判断。
- **补齐同形普通词**：「付款人」「申报」「向往」「常委」「于是」「任何」「何时」「万一」「时代」「时尚」等（首字皆为姓氏）。

## 改进

- **真名识别不降**：44 项正负例回归全过，随机人物盲测 54/54（100%），1.4.10.4 的 32 项用例也全部保持通过。
- **生僻名与单名**：标签明确时（`姓名：曹操`）不再因名字用字不在常用表而漏；单名「李方」「高圆」能识别。
- **两端同构**：Windows/Linux（`pdfmask._name_ok`）与安卓（`Detector.nameOk`）逐行对应，`dev/check_rule_parity_text.py` 覆盖 6 张词表与 3 条正则。

## English

**English** | [中文](#14105)

Update level: recommended (builds on 1.4.10.4 by turning name detection into three structured layers)

> **One line**: 1.4.10.4 used a word blacklist against 陈述/回避; this release replaces the weak core so role words can no longer slip in just because their first character is a surname, without losing rare or single-character names.

### Fixed

- **"First character is a surname" no longer means "is a name".** Two more layers: anything ending in 人/员/者/比/个/位/份/项 is rejected, and strings of three or more characters ending in 方/长/会/局/所/行/委/办 are rejected. 付款人, 申报人, 董事长, 施工方 and 合格率 are now blocked structurally rather than word by word.
- **Labelled lines without a value were masked as a whole.** In 申请人申请回避 the label has no value; a colon or comma is now required for strong context.
- **"某先生与某女士" misaligned on the second name.** The honorific pattern had no left boundary, so the second match started at 生 and captured the second name. The first character now excludes 生/士/先/女/与/和/及/跟.
- **Honorifics swallowed an extra character**; suffixes are stripped before the check.
- **More same-shaped ordinary words** (付款人, 申报, 向往, 常委, 于是, 任何, 何时, 万一, 时代, 时尚).

### Improved

- **No loss of recall**: 44 boundary cases pass, the randomised blind test is 54/54 (100%), and all 32 cases from 1.4.10.4 still pass.
- **Rare and single-character given names** are still caught (`姓名：曹操`, 李方, 高圆).
- **Both implementations stay in lockstep** (Windows/Linux `_name_ok` and Android `nameOk`), checked by `dev/check_rule_parity_text.py` across 6 tables and 3 regexes.

# 1.4.10.4（2026-12-05）

**中文** | [English](#14104)

更新级别：建议（误遮与漏遮一起修；扫描件增加文件层面的脱敏）

> **一句话**：角色词、虚词不再被当成姓名糊掉；证人、记录员等角色后的人名不再整条漏掉；扫描件打码后，PDF 里的原图也被真正抹除。

## 修复

- **公文里的角色词、虚词被当成姓名遮掉**。「申请人陈述未缴纳」「申请回避」「这的时候」这类句子，以前会把「陈述」「回避」「时候」遮掉——「回」「时」「陈」都是姓氏表里的字，形状又符合「姓 + 名」。现在用一份 136 词的公文/法律文书虚词与角色词表在判定入口整词拦截，真姓名（如「陈述一」）不受影响。
- **证人、记录员等标签后的姓名整条漏掉**。「证人：」「记录员：」「仲裁员：」「法定代表人：」后面的名字以前不识别，只遮了旁边的身份证号。标签表已补齐，并覆盖「姓名」「签字」「称谓」几种写法。
- **装订边切掉行首一两个字，标签认不出**。「申请人：」被扫成「请人：」、「仲裁员：」变成「裁 员：」时，后面的人名整条漏掉。现在按「行首/空白/标点 + 残缺词 + 冒号」的强形状容错，正文里没有冒号的「请人吃饭」不受影响。
- **住址跨行只遮前半截**。「住××省××市 / ××区××路…」这种从行政层级中间折行的地址，现在两段一起遮。

## 安全

- **扫描件打码后，PDF 内嵌原图同步抹除**（桌面端）。以前马赛克只是盖在整页底图上的一层新图，视觉上盖住了，但把 PDF 里的图片抽出来仍能看到完整原文；现在图片按像素抹除并在保存时做垃圾回收，已验证打码区域提取不出原文。安卓端本来就把马赛克画进页图，不受影响。

## 其它

- 三端姓名规则保持同源：136 词黑名单与三条姓名正则两端逐字一致，新增 `dev/check_rule_parity_text.py` 做文本级校验、`dev/test_name_rules.py` 做通用场景回归（32 项）。
- 官网版本号、JSON-LD `softwareVersion`、下载链接同步到 1.4.10.4。

# 1.4.10.3（2026-11-30）

**中文** | [English](#14103)

更新级别：建议（官网换到新地址，程序里的链接要对上；顺带清掉更新弹窗里的一条噪音）

> **一句话**：官网搬进主仓库后地址变了，这一版把三端程序与文档里的旧链接全部换新，并清掉更新弹窗里那条本不该出现的升级提示。

## 调整

- **官网地址统一**。官网原在独立仓库（`…/pdf-site/`），现已并入主仓库，新地址是 <https://neurotracee.github.io/pdf-privacy-masker/>，旧地址只保留一个跳转页兜底。三端程序与文档里的旧链接全部换新：桌面端首页页脚与「关于」窗、安卓「关于」面板、README（中英双语文字链接与徽章）、两份使用说明、`llms.txt`、CHANGELOG。

## 修复

- **更新弹窗里多出一条「升级提示」**。发布正文里那段「从旧版升级需要手动下载一次」本来是给用户看的说明，却被当成一条更新内容列进弹窗，混在真正的修复条目里。现在解析时会跳过只讲「怎么升级 / 要不要手动下载」的章节；而「修复：下载回来的包是 .zip」这类真正的变更仍然保留——这一条两端都有回归测试盯着，不会改回去。

## 其它

- 官网首页的版本号、JSON-LD 里的 `softwareVersion`、四个下载按钮指向的文件名，一并更新到 1.4.10.3。

## English

**English** | [中文](#14103)

Update level: recommended (the official site moved, so the links inside the apps need to match; also clears one stray line from the update dialog)

> **One line**: the official site moved into the main repository. This release points every link in the apps and docs at the new address, and removes an upgrade note that had leaked into the update dialog.

### Changed

- **Official site address unified.** The site used to live in a separate repository (`…/pdf-site/`) and now lives in the main one at <https://neurotracee.github.io/pdf-privacy-masker/>; the old address keeps only a redirect page. All old links in the three apps and the docs were replaced: desktop footer and About window, Android About panel, README (both languages, text links and badges), both user guides, `llms.txt` and the changelog.

### Fixed

- **An upgrade note showed up as an update item.** The paragraph explaining "upgrading from an older build needs one manual download" was being parsed as a changelog entry and listed next to real fixes. Sections that only explain how to upgrade are now skipped, while real entries such as "Fixed: downloaded package arrived as .zip" are kept — both platforms have regression tests for exactly this.

### Other

- The site's version label, the `softwareVersion` in its JSON-LD, and the file names behind the four download buttons were bumped to 1.4.10.3.



# 1.4.10.2（2026-11-29）

**中文** | [English](#14102)

更新级别：**强烈建议**（修掉「检查更新永远说已是最新」和「正常关软件被当成崩溃」两个误报）

> **一句话**：这一版修的是两个「明明有事却装作没事」和「明明没事却报警」的问题——检查更新从这版起才能真正看到新版本；正常关窗口、被手机杀后台不再被当成崩溃，不再催人去看日志提工单。

> **重要：从 1.4.10.1 及更早版本升级，只能手动下载一次。**
> 旧版本体内跑的是有缺陷的更新检查逻辑，它看不到 1.4.10.2，点「检查更新」会显示「已是最新」。请到发布页手动下载对应安装包覆盖安装；从这版之后，更新检查恢复正常。

## 修复

- **检查更新只看第一页，发满 20 个版本后就再也查不到新版**。发布列表是按「旧 → 新」排的，接口固定每页取 20 条，仓库版本数超过 20 后，程序只看到最老的 20 个，于是认定最新版是很久以前的版本，点「检查更新」永远显示「已是最新」，不报错、不弹窗，用户只会以为作者不更新了。现在会按页往后翻（最多 5 页），第 2 页起网络失败或限流都不影响已经拿到的结果，也不会因此误判「这个源不可用」而切到更难连的源。Windows / Linux / 安卓三端同一套逻辑，都已修正。
- **正常退出被误报成崩溃**。以前只要「上次运行的日志最后一行不是『程序正常退出』」就判定崩溃，于是关控制台窗口、任务管理器结束进程、关机、系统清理后台，全都被当成异常结束，下次一开就弹「上次好像崩溃过，去提交 issue / 看日志」。现在改为**只有日志里真的出现未捕获异常（FATAL）才算崩溃**，与安卓端判据一致；某一步操作失败但程序还在运行（ERROR）也不再算崩溃。
- **同一个崩溃不反复打扰**。桌面端记下已经提示过的会话，刷新页面不再弹；安卓端记在本地设置里，转屏、切回前台、关掉重开都不再重复弹，在日志面板里看过也算看过。

## 其它

- 安卓单元测试此前因为一处界面参数缺失而整体编译不过，现已补齐，回归测试重新可跑。
- 一像素高的退化页面在倾斜校正时会刷一串数值计算警告，已加保护，不再写红字日志。

## English

**English** | [中文](#14102)

Update level: **strongly recommended** (fixes two false signals: updates that were never found, and clean exits reported as crashes)

> **Upgrading from 1.4.10.1 or earlier requires one manual download.** Old builds carry the broken update check and will report "already up to date". Download the package from the release page and install over the old one; from this version on, update checks work again.

- **Update check only read the first page.** Release lists are ordered oldest → newest with a fixed page size of 20; once the repository passed 20 releases the app only saw the oldest batch and concluded the newest version was ancient, silently showing "already up to date". It now pages through (up to 5 pages); failures or rate limits from page 2 on no longer discard the results already fetched, nor mark the channel dead. Fixed on all three platforms.
- **Normal exits were reported as crashes.** Any session whose log did not end with an explicit "clean exit" line was treated as a crash — closing the console window, ending the process from Task Manager, shutting down, or the system reclaiming background apps all triggered the "last run may have crashed, open the logs / file an issue" prompt on next launch. A crash now requires an actual uncaught exception (FATAL) in the log, matching the Android rule; a failed step (ERROR) no longer counts.
- **One prompt per crash.** The desktop build remembers which session was already reported and does not prompt again on reload; Android stores it locally so rotation, returning to the foreground, or relaunching do not repeat the dialog.
- Android unit tests now compile again (a missing UI parameter was fixed), and a degenerate one-pixel page no longer produces a stream of numeric warnings during skew correction.

# 1.4.10.1（2026-11-28）

**中文** | [English](#14101)

更新级别：建议（三端加入官网入口，小补丁）

> **一句话**：三端界面里都能一键打开官网（Windows / Linux 在关于窗与页脚，安卓在关于面板），点一下进浏览器，打不开就复制地址。

## 新增

- **三端官网入口**。官网 <https://neurotracee.github.io/pdf-privacy-masker/>（2026-11-28 上线）接进界面：Windows / Linux「关于」窗与首页页脚、安卓「关于」面板各一行，点击开浏览器，失败退回复制。地址集中为 `SITE_URL` 一个常量。

## 修正

- **Windows exe 属性固定版本号**。上一版 `filevers`/`prodvers` 仍为 `1.4.9.1`，本版三处（程序、安卓、属性）统一为 `1.4.10.1`。

## 文档

- README 中英双语在官网一行下标注上线日期（仅 README 标注，界面不显示）。

# 1.4.10.0（2026-11-24）

**中文** | [English](#14100)

更新级别：建议（双端新增运行日志，Windows 同时补上 Linux 打包）

> **一句话**：两端都能「记日志、看日志、导日志」了——出问题不用再靠猜，打开设置就能看到当时发生了什么；日志只记事件，不碰你的 PDF 内容。

## 新增

- **运行日志（Windows + 安卓）**。应用一打开就在后台记录运行过程：启动环境、导入（只记页数与识别条目数）、打码导出（只记处理条数）、中止与异常堆栈。按天分文件（`logs/YYYY-MM-DD.log`，UTF-8），只保留最近 **365 天**，启动时自动清理更早的。
- **崩溃留痕与提示**。未捕获异常会被日志钩子记下完整堆栈；下次启动若检测到上次是异常结束，会提示用户去「设置 / 关于 → 查看运行日志」看现场。安卓端只按「真·未捕获异常」判定，避免把系统正常回收进程误报成崩溃。
- **日志查看 / 复制 / 导出**。设置和关于页都有入口：默认看「本次打开」的日志；可按日期查看最近一年，也可选年月日+时分精确定位到当时的错误。支持一键复制，或导出一份 TXT 到用户选定的目录。
- **按范围清除**。可选起止日期删日志，两步确认（先选范围，再弹窗确认），删完不可恢复。
- **开源平台反馈引导**。内置反馈模板：版本号、机型系统、问题一句话、复现步骤（① 打开… ② 点开… ③ 结果…）、实际 vs 预期，并给出一键复制模板与 GitHub / Gitee 的 issue 入口。
- **隐私红线**：日志只记事件，**不记录** PDF 内容、文件名、识别出的证件号 / 手机号 / 姓名 / 地址；另有兜底脱敏（≥11 位连续数字打成 `[数字]`、邮箱打成 `[邮箱]`）。

## 新增（Linux 打包）

- **Linux 版（AppImage）**。新增 `pdfmask-linux.spec`（onedir）与 `dev/build_linux_appimage.sh`，由 `.github/workflows/linux-appimage.yml` 在 ubuntu-22.04 上构建：每次有 tag 的 Release 发布后自动跑，把 `PDFPrivacyMasker-<版本>-x86_64.AppImage` 挂到该 Release。Linux 二进制只能在 Linux 上打，所以这条链路全在 CI 里，本机不参与。
- **CI 冒烟三关**：`--about` 能打印署名、`--ocr-check` 能定位到包内 OCR 模型、`PDFMASK_NO_OPEN=1` 启动后首页返回 HTTP 200；任一不过就不传包。

## 内部

- 新增 `pdfmask_log.py`（Windows）与 `LogStore.kt`（安卓）两套等价的日志核心：按天写入、session 前缀、365 天清理、`sys.excepthook` / `Thread.setDefaultUncaughtExceptionHandler` 崩溃捕获、脱敏。
- `pdfmask.py`：新增 `/api/logs/meta|session|day|range|since|export|delete` 接口；`main()` 最先初始化日志，`srv.serve_forever()` 退出时记「程序正常退出」。
- `pdfmask_webui.py`：设置与关于页新增「运行日志」入口与日志弹窗（标签页、复制、导出、两级清除确认、反馈模板）。
- `pdfmask.py`：打开文件/文件夹抽成 `_open_path()`（Windows `os.startfile`，Linux `xdg-open`）；`_fatal` 在非 Windows 下打到 stderr；选文件夹在 Linux 上借 `zenity` / `kdialog`，都没有则回落到页面手填；启动提示加 `flush=True`，否则输出重定向时地址会卡在缓冲区。
- `pdfmask_update.py`：`UPDATE_ASSET_SUFFIX` 按平台取 `.exe` / `.AppImage`；`PLATFORM_SUFFIXES` 增加 `.appimage`，防止把一个平台的包当成另一个平台的更新。
- 构建脚本与 spec 在流水线里始终取默认分支（tag 只决定「要构建哪份代码」）：给旧版本补 Linux 包时，不会因为那个 tag 里还没有这些脚本而失败。

---

# 1.4.9.0（2026-11-19）

**中文** | [English](#1490)

更新级别：建议（安卓端新增功能，两端版本号对齐）

> **一句话**：安卓按返回多了一个「临时保存」，框选、擦除、勾选都留着，下次打开在首页接着编辑；Windows 端无功能改动。

**开发模型**：本次改动由 **DeepSeek-V4.1-Flash** 完成。

## 新增

- **安卓：临时保存与首页续作**。返回时可选「临时保存」，把源 PDF 与当前状态（框选、擦除笔画、勾选、当前页）存进应用私有目录；首页出现「上次没编辑完」卡片，点「继续编辑」原样接上，「丢弃」需二次确认。只保留最近一份草稿；源 PDF 一并复制，原文件被删/改名也能打开；恢复时只重读文字层、不重新识别，避免你手动删掉的框又冒回来。

## 优化

- **退出确认框重排**。四个按钮挤一行时，360dp 屏上主按钮会被压成竖排单字，英文「Save, then leave」还会折行。现在主按钮独占一行、次要操作等分一行，英文文案改短并锁单行；中英两种界面逐张截图核对。

## 内部

- 新增 `core/DraftStore.kt`（草稿读写，org.json 手写序列化，先写临时文件再改名避免半截 JSON）与 `DraftStoreTest`（8 项：往返、空勾选、版本不符即丢弃、源文件缺失即视为无草稿等）。
- `LeaveConfirmDialog` 内容抽成 `LeaveConfirmContent`，便于在截图测试里核对窄屏与英文排版（`Dialog` 是独立窗口，直接截图抓不到）。
- 测试：安卓 126 项单测全过；新增截图用例 `17-home-with-draft` / `18`、`19-leave-dialog` / `20-leave-dialog-english`。
- Windows 端本版无功能改动，仅版本号对齐（exe 冒烟 263 项命中无残留）。

# 1.4.8.2（2026-11-18）

**中文** | [English](#1482)

更新级别：建议（缺陷修复，两端同步）

> **一句话**：扫描件里那些「被保险人：险人：某姓名」的重复标签，以前会把「险人」涂掉、真名漏掉；现在认得出来。

**开发模型**：本次改动由 **DeepSeek-V4.1-Flash** 完成。

## 修复

- **扫描件重复标签导致真名漏打、标签被误打**。OCR 会把长标签的末尾两字再吐一遍（「被保险人：险人：某姓名」），程序按「标签后那串字就是值」取值，取到「险人」；前面有冒号时姓氏校验会放宽，于是它被当成人名。现在若取到的这一串正好是前面标签自己的结尾，就判定为 OCR 重复、跳过，从下一个冒号之后重新取值。
- **字段名被当成姓名涂掉**。「申请人签字：某姓名」里的「申请人」以「申」开头、「请人」不像地名后缀，整串被判成人名。已把申请人 / 被保险人 / 投保人 / 受益人 / 委托人 / 经办人 / 收件人等角色词加入姓名停用词表。
- **自检一项检查长期误报**。不是打码问题，是脚本问题：上一版把矩形换成本项目自有类型，而底层渲染接口只认自己的矩形与元组，收到别的一律**静默忽略并渲染整页**，一小块区域被放大成整页来算边缘密度（1.3%），于是长期报「边缘密度未下降」。新增 `pdfengine.raw_rect()` 转换后，同一区域真实数值 8.7% → 2.3%。

## 内部

- `pdfengine.raw_rect(r)`：把自有矩形转成底层矩形，给测试脚本用；同时在接口层写明「参数类型不对会被静默忽略」这个坑。
- 验证：刁难文档 4 全部 86 条通过（此前 P7 泄漏 1 条）；hard2 / hard3 / hard25、OCR 端到端、误报清单、进度面板 18 项、自检 18 组全部通过。
- 两端版本号对齐到 1.4.8.2；安卓端无功能改动，只是跟着出包。

# 1.4.8.1（2026-11-18）

**中文** | [English](#1481)

更新级别：建议（缺陷修复，两端同步）

> **一句话**：三处「看着像卡住 / 切不干净」的小毛病修掉了，进度面板挪到窗口正中；顺手把 PDF 内核收进一层转接头。

**开发模型**：本次改动由 **DeepSeek-V4.1-Flash** 完成。

## 修复

- **安卓：手动框选 / 橡皮擦切换「慢半拍」**。手势处理器只在页面尺寸变化时重建（重建会打断正在进行的拖动），但块内读到的是注册那一刻的模式值；按钮已改状态、手势还攥着旧值，于是「偶尔」不生效、翻页后更明显。改用 `rememberUpdatedState` 让手势永远读最新值，既不打断拖动也不会读到旧值。
- **安卓：拖动中的虚线框跟着模式变色**。以前固定蓝色，切到橡皮擦后看着像「模式没切过去」；现在手动=蓝、橡皮擦=绿，与松手留下的标记一致。
- **Windows：放大镜里补上正在拉的虚线框**。以前镜子里只放大纸面、看不到框，细小文字很难对准；现在按同一缩放比例实时画出，手动=红、橡皮擦=蓝，小于 1 像素自动隐藏。
- **Windows：进度面板移到窗口正中**。上一版贴底，压着页码与操作栏；现在两条进度条和三个按钮都在视野中心。

## 内部

- **新增 `pdfengine.py`（PDF 引擎转接头）**：把打开 / 页数 / 尺寸 / 渲染 / 逐字坐标 / 抹除 / 贴图 / 表单域 / 注释 / 书签 / 保存收敛为一组接口，产品代码里只有这一个文件 `import pymupdf`。自带 `Rect` 实现（并集 / 交集 / 平移 / 缩放 / 取整 / 判空语义对齐），只在进出底层时转换，换内核不用再动业务代码。
- `pdfmask.py` / `pdfmask_ocr.py` 里 40 处 `pymupdf.*` 全部收编；OCR 渲染改走 `render_page()`，避免把自有矩阵直接递给底层（底层会静默退回 1 倍图，画面糊了却不报错）。
- 验证：同一份 PDF 新旧版打码输出**除尾部 16 字节随机文档 ID 外逐字节相同**。

# 1.4.8.0（2026-11-18）

**中文** | [English](#1480)

更新级别：建议（功能新增，两端同步）

> **一句话**：拖文件进来不再只有一个转圈——窗口底部会出现一块进度面板，上面是当前页的进度、下面是整个文件的进度，还能暂停、继续、停止。

**开发模型**：常用、惯用、主要是 **DeepSeek-V4.1-Flash**——大多数场景和功能维护升级都以它为核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。本次改动由 DeepSeek-V4.1-Flash 接手完成。

## 背景

打开一份 PDF 时要逐页读文字、扫描件还要跑一遍 OCR，慢的时候要几十秒。这期间界面上只有一个转圈和一句「正在识别…」：不知道跑到第几页、不知道还剩多久、想停也停不下来，容易被当成卡死。

## 新增

- **底部居中的进度面板（两端一致）**：
  - 第一行：当前阶段（读取文件 / 读取文字层 / 识别扫描页 / 定位敏感信息 / 打码 / 保存）+「第 3 / 12 页」+ 右侧总百分比；
  - 第二行：**当前页**进度条（这一页内部的进度，逐字识别时按检测框推进）；
  - 第三行：**整个文件**进度条（渐变 + 流光，在动就是没卡住）；
  - 第四行：**暂停 / 停止**，暂停后第一颗按钮变成**继续**。
- 扫描件 OCR 阶段，「第 x / y 页」按**需要 OCR 的页数**算，并标注「扫描页」，不会出现「第 1/1 页」却跑很久这种看不懂的数字。
- 保存（打码）阶段同样有两条进度：当前页在渲染 / 马赛克 / 编码哪一步，文件整体到第几页。

## 实现要点

- 两端同一个模型：任务状态机（页码、本页比例、总进度、暂停、停止）由工作线程更新，界面只负责画。
- 暂停发生在**页与页之间的安全点**，不打断 pymupdf / onnxruntime 的底层调用；因此停下来不会留下半页的坏状态，点「继续」从下一页接着跑。
- 停止抛一个专门的取消信号（安卓 `JobCancelled` / 桌面 `JobCancelled`），一路冒到界面层显示「已停止」，不会被当成「解析失败」，也不会在缓存里留下半成品文件。
- 安卓端的进度数字与界面同源：`OcrEngine.readPage` 按「前处理 → 摆正 → 检测 → 逐框识别 → 分行」报比例；桌面端 `page_lines` 同一套阶段。
- 面板本身不引额外依赖：三个按钮图标是 Canvas 画的，进度条是圆角矩形 + 渐变 + 流光。

## 验证

- 安卓单测新增 `JobControlTest`（暂停真的冻结、停止真的抛出、停止能叫醒等待中的线程、停止后 resume 不会复活）。
- 界面截图核对新增「进行中 / 已暂停」两张（`app/build/ui-shots/09-*`、`10-*`）。
- 桌面端新增 `dev/test_job_progress.py`：直连 `detect()` 校验页码递增与总进度单调；校验暂停后 0.8 秒内进度冻结、继续后重新上升、停止抛 `JobCancelled`；再用真 HTTP 跑一遍上传与 `/api/job`、`/api/job/pause|resume|stop`（18 项全过）。
- 面板版式单独出图核对：`dev/make_job_panel_preview.py`（用程序真正在浏览器里跑的那份 HTML 渲染）。

## English

<a id="1480"></a>

**New: progress panel (both clients).** Opening a PDF used to show nothing but a spinner. Now a card sits at the bottom centre with two bars — the current page's progress and the whole file's progress — plus a page counter ("page 3 of 12"), a stage label, and Pause / Stop buttons that turn into Resume / Stop when paused. Scanned pages count the page numbers in OCR terms and say "scanned", so the numbers match what is actually happening. Masking/export gets the same two bars.

Pause happens at a safe point between pages, so pymupdf/onnxruntime native calls are never interrupted and stopping never leaves a half-written page behind. Stop raises a dedicated cancellation signal that surfaces as "stopped" instead of an error, and no partial file is left in the cache.

Verified by the new `JobControlTest` (Android), two UI screenshots (running / paused) and `dev/test_job_progress.py` on the desktop side (18 assertions, including a real HTTP round-trip against `/api/job` and its pause/resume/stop endpoints).

# 1.4.7.5（2026-11-16）

**中文** | [English](#1475)

更新级别：强烈建议（安卓端坐标、橡皮擦、编辑状态三项）

> **一句话**：再次导入同一份文件不再自动套用上次的橡皮擦和手动框；橡皮擦变成纯减法，怎么叠划都不会复制出重复内容；字框改成按墨迹逐字实测，倾斜页也不再朝右上漂、末字不再露边。

**开发模型**：常用、惯用、主要是 **DeepSeek-V4.1-Flash**——大多数场景和功能维护升级都以它为核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。本次修复由 DeepSeek-V4.1-Flash 接手完成。

## 问题现象（用户反馈，影响 1.4.7.4 及更早）

- 应用不关，处理完一份文档导出后再导入同一份（或换一份），上次的橡皮擦框、手动框仍然留在页面上，坐标还按旧文件算；
- 在橡皮擦区域反复框选、叠好几层，局部会冒出「被复制粘贴」的重复内容，像多了一层；
- 打码覆盖不准：第 4 页「乙方签字 某姓名」的「东」右半部分裸露，「甲方签字 某姓名」后两个字底部残留；第 5 页家庭住址的打码随文字从左向右上偏移、下方内容漏打；「担保人 某姓名」的「何」偏左下。

## 根因

1. **编辑状态从来没被清过**：`reset()` 与 `load()` 都只重置页码与勾选，`erasers` 与 `nextManualId` 原样留着，等于把上一份文件的擦除坐标直接套到新文件上。
2. **橡皮擦的实现方向反了**：旧做法是「先整片打码，再用备份位图把擦除区域的原像素贴回去」。贴回要经过缩放取整，叠加多层时取整误差累积，同一块像素被贴了两次，看起来就是内容被复制。
3. **倾斜反算用了正向矩阵**：`unrotateBox` 本该用逆矩阵 `[cos, sin; -sin, cos]`，实际写成了正向，位移被放大成 2θ，字框顺着倾斜方向越飘越远。
4. **字框只靠比例猜**：拿 det 紧框宽度 × CTC 比例切字，末字经常短一截，内部字也没有对齐到列墨迹的谷值。

## 修复范围（安卓端）

- **编辑状态**：`reset()` 退出前先记快照，`load()` 开头无条件清空擦除与手动框；新增 `docKey`（`文件名|文件大小`）把状态绑到具体文件，默认**不**恢复。设置页新增「同一份文档再次导入时，保留上次的编辑与橡皮擦状态」勾选（默认关闭），模式栏新增「恢复默认」按钮，随时一键回到初始状态。
- **橡皮擦**：改为**减法语义**（`MaskRegion.subtract`，一个矩形最多切成 4 块）。被擦的位置根本不会被写入像素，结构上不可能产生副本。预览与导出共用同一份减法实现，看到什么就导出什么。
- **坐标换算**：`unrotateBox` 改用逆矩阵；新增 `AlignMap` 统一「检测图 → 摆正图 → 页面点」的三层换算，裁剪一律在摆正图上取，倾斜页不再差半行。
- **逐字切分**（`CharLayout`）：行带用墨迹实测（限紧框 ±0.55 字高窗口，取与紧框重叠最多的连续有墨行段）；横向等宽 CJK 按墨迹等分、非等宽走 CTC 比例；边界吸附到列墨迹投影的谷值；最后强制严格单调并留最小间距。Otsu 阈值按裁图直方图自适应（夹在 60~200），灰底、黄底都能切准。全部是通用机制，没有针对任何文档调参。

## 验证

- 安卓单测 **109 个全过**（0 失败 / 0 跳过）：新增 `MaskRegionTest`（含 40 个重叠框的并集面积精确等于「原区域 − 擦除区」）、`CharLayoutTest`（末字贴墨迹右端、内部边界吸附谷值、数字保留 CTC 间距）、`SkewGeometryTest`（5 个角度 × 4 点往返误差 < 0.02px）、`RealScanGeometryTest`（真人扫描夹具回放）。
- 夹具回放目检：`hard4_p4`（skew −1.10°）、`hard4_p5`（0°）、`hard4_p5_skew`（+1.2°）、`waybill_p1` 四组，逐字框贴合、倾斜页跟字走、末字不露边；同组旧算法框对照可见明显偏移。
- 真机（8 页拍照件）：识别 115 处 / 已选 114，姓名、身份证号、手机号、地址、车牌均落在文字行上。

## English

<a id="1475"></a>

**Fix (Android).** (1) Editing state is now reset on every load: `reset()` snapshots first, `load()` clears erasers and manual boxes unconditionally, and a new `docKey` (`name|size`) binds state to a file — nothing is restored by default. A new Settings toggle ("keep last edit/eraser state for the same document", off by default) plus a "restore defaults" button in the mode bar give explicit opt-in. (2) The eraser is now pure subtraction (`MaskRegion.subtract`): erased pixels are never written at all, so stacking selections can no longer duplicate content; preview and export share the same code path. (3) Coordinate mapping was wrong: `unrotateBox` used the forward rotation matrix instead of the inverse, doubling the offset to 2θ; a new `AlignMap` makes the detect-bitmap → aligned-bitmap → page-point conversion explicit, and crops are taken on the aligned bitmap. (4) Glyph boxes are now measured from real ink (`CharLayout`): the row band is found by ink overlap within ±0.55 em of the tight box, wide CJK is split by ink extent, others keep CTC ratios, boundaries snap to ink-projection valleys, and monotonic ordering plus a minimum step is enforced. Otsu threshold per crop (clamped 60–200) adapts to grey/yellow backgrounds.

Verified by 109 unit tests (0 failures) including a 40-overlapping-cuts area check, plus replay of four real scan fixtures at 0°, −1.10° and +1.2° skew.

# 1.4.7.4（2026-11-16）

**中文** | [English](#1474)

更新级别：强烈建议（安卓端框选与橡皮擦问题）

> **一句话**：打码框改由「检测紧框 + 本页行距」定位，不再整行偏上、不再只盖住字的上半截；橡皮擦在放大视图里终于可用，缩放后画面也不再往右下漂。

**开发模型**：常用、惯用、主要是 **DeepSeek-V4.1-Flash**——大多数场景和功能维护升级都以它为核心骨架；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。本次修复由 DeepSeek-V4.1-Flash 接手完成。

## 问题现象（用户反馈，影响 1.4.7.3 及更早）

- 第 8 页「名下车牌车辆」的车牌号只盖住文字上半部分；
- 「执行员」「书记员」的框整体偏上一行，甚至碰不到名字；
- 「被执行人电子邮箱」同类偏上；
- 点「橡皮擦」后拉框仍然生成手动框选，且预览里看不到任何擦除效果；
- 双指放大到一定倍数后，视图不留在手指下的位置，而是向下方、右方偏移，越放大越明显。

## 根因

1. **字框纵向来源不对**：检测网络给的是「外扩后的行框」（含行距与相邻行），旧代码再乘 0.58 估字高。拍照件对比度低时外扩框可达一个行距，框就压在行间或上一行上。
2. **橡皮擦只接了按钮**：全屏放大视图里 `editMode` 被写死为 0，在那里拉框永远走手动；预览画布也没有绘制橡皮擦区域，看起来像没生效。
3. **缩放锚点算法把位移算了两次**：锚点缩放后再叠加两指中心位移，每帧多出 `(Δc)(1-k)` 的误差，倍数越大漂得越远；另外双指抬起一根后，单指平移会用「捏合前」的旧坐标做差，造成一次突跳。

## 修复范围（两端同构）

- 字形上下边改用**检测概率图的紧框**（外扩之前那一段，就是笔画本身），不再依赖比例猜测；再按**本页行距**封顶（不超过行距 0.68，居中不动），避免蹭到邻行。属于通用机制，不对任何具体文档调参。
- 橡皮擦：放大视图里可直接切换「手动框选 / 橡皮擦」；预览里把划过的小块**贴回原图像素**并描淡绿虚线；只恢复这一小块、不删除标记框、不连带后方号码；轻点撤销上一笔（不再同时触发放大）。
- 缩放：锚点缩放与跟随平移一步算完（`PageZoom.pinch`），双指同时缩放+平移也不漂；双指抬起一根时重置基准，不再突跳。

## 验证

- 安卓单测全过：`PageZoomTest`（含 200 帧随机叠加手势不漂移）、`EraserRestoreTest`（只恢复框内像素、越界自动收紧、尺寸不符不乱贴）、`UpdateApkCacheTest` 等。
- 刁难文档（8 页拍照件）逐页复核：第 8 页标签（申请执行人／被执行人／公民身份号码／联系电话／电子邮箱）保持可见，姓名、身份证号、电话、邮箱、地址、车牌均落在文字行上；此前整行偏上的情况消失。

## English

**Fix.** Glyph boxes now come from the detector's *un-expanded* tight box (the strokes themselves) and are capped by the page's line pitch (<= 0.68 pitch, centred), so masks no longer sit a line high or cover only the top half of a glyph. The eraser now works in the full-screen preview (previously `editMode` was hardcoded to 0 there) and restores only the drawn patch, with a visible green dashed outline; tapping undoes the last erase. Pinch zoom uses a single anchored formula (`PageZoom.pinch`), removing the `(Δc)(1-k)` drift, and re-syncs when one finger lifts.

Tested on the 8-page photo document: labels stay readable, names/ID/phone/email/address/plate all mask on their own line.

---

# 1.4.7.3（2026-11-16）

**中文** | [English](#1473)

更新级别：可选（仅安卓应用内更新的缓存清理）

> **一句话**：应用内更新下载失败 / 中断时，半成品安装包现在会立刻删掉，不再留在缓存里占地方。

## 修复：安卓应用内更新的临时文件残留

- 下载中断、网络断开、内容不完整、下到的不是安装包、版本对不上等**任何失败路径**，都会删除缓存目录里的半成品 `download.part`（原来只在下次点更新时才清）。
- 保留策略不变：下载目录用固定文件名，每次下载开头先清一次；所以中断 100 次也只会有 1 个残包，不会被覆盖安装留下、也不会一直堆着。
- 已下好、只差「安装应用」权限的正式包仍会保留，供「继续安装」用。
- 新增 `UpdateApkCacheTest`（Robolectric，4 例）验证：100 次中断只留 1 个 part、`clean` 清掉残包与旧包、`keep` 保留待安装包、目录按需创建。

## English

**Fix (Android in-app update).** Any failed or interrupted download now deletes the partial `download.part` immediately instead of leaving it in the cache until the next update attempt. The download folder still uses fixed filenames and is cleaned at the start of every download, so 100 interrupted attempts still leave at most one partial file. An already-downloaded APK waiting only for the install permission is kept for "Continue". Added `UpdateApkCacheTest` (4 Robolectric cases).

---

# 1.4.7.2（2026-11-16）

**中文** | [English](#1472)

更新级别：可选（说明与发布策略更新，打码功能与 1.4.7.1 完全相同）

> **一句话**：两端「关于」页与随包文档统一补上开发模型说明；Gitee 发布策略明确为「最新版 + 上一版两端都留」。

## 开发模型说明

常用、惯用、主要是 **DeepSeek-V4.1-Flash**——大多数场景和功能维护升级都以它为**核心骨架**；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。Windows 的 `--about` / 「关于」窗口、安卓「关于」页、README、随包 `使用说明.txt`、`NOTICE.md`、`ADDITIONAL-TERMS.md`、更新日志与发布页均已统一。发行包的署名原句按 AGPL 附加条款保留不变，新增的只是补充说明。

## 发布策略

Gitee 附件总额度只有 1 GB（按仓库所有版本累计），现在**只保留最新版与上一版两个版本的 Windows exe + 安卓 apk + SHA256SUMS**；更早版本统一清理，只留更新说明，用户只能到 GitHub 发布页查看和下载旧版本（发布页与 README 中部均给出具体链接）。Windows 最新版**同样在 Gitee**，不再表述为「只发布在 GitHub」。

---

# 1.4.7.1（2026-11-16）

**中文** | [English](#1471)

更新级别：强烈建议（两端都建议更新）

> **一句话**：打码不再「整行糊掉」——字段标签和上下文保留、相邻行不连片、打码块按字符形状自适应；两端新增橡皮擦，只擦误框的一小块；安卓扫描件补上倾斜校正。

## 修复：过度打码 / 误伤正常文字

- **字符框高度**：OCR 检测框是整行外接框（含行距与 padding），实测高度约为真实字高的两倍；以前直接拿它当单字矩形，打码块向上、下各多盖半行，相邻两行连成一片、上一行的灰条还会压住下一行字符。现在按行高的 0.58 居中收窄，宽度下限同步改为按真实字高计算。
- **按隐私类型分块**：姓名 / 日期 / 地址 / 电话不再混在一起合并。以前同一行隔几个字的字段被并成一条长灰带，把「申请执行人：」「被执行人：」「公民身份号码：」「电子邮件发送至」这些标签和冒号一起吃掉；现在同类、且几乎首尾相接的字符才合并，间距阈值从 1.2 倍行高收紧到 0.35 倍。
- **自适应形状**：打码区域由同类隐私信息的实际字符位置拼成，不再是固定标准矩形；轻微倾斜的扫描页先摆正再检测，框再转回页面坐标，灰块不会沿倾斜方向偏移。
- 地址兜底规则不再把「乙方」「甲方」当地址打掉；跨行手机号必须两段都像号码才认，不再把账号末尾两位当成手机号。
- 安卓端补上与 Windows 端同源的倾斜估计（0.25° 粗扫 + 0.05° 细扫，投影方差判据），检测前摆正、检测后框回转；以前只有 Windows 有。

## 新增：手动框选 / 橡皮擦模式切换（两端）

- 界面上并排两个按钮：**手动框选**（左）与 **橡皮擦**（右）；再点一次当前按钮退出编辑模式。
- 拖动手势与放大镜两种模式共用：框选时放大镜显示要打的区域，擦除时同一放大镜帮你对准前缀和冒号。
- **橡皮擦只恢复像素，不删除标记框**：在打码前的原页上取对应小块贴回，严格局限在你划过的矩形内。「公民身份证号：」这几个字可以擦回来，后面的号码仍然保持马赛克；双击可撤销最后一笔擦除。
- 安卓输出流程同步支持橡皮擦（打码前备份原页，再按矩形恢复）；Windows 端预览与最终 PDF 都应用同一份擦除数据。

## 关于开发模型

**常用、惯用、主要是 DeepSeek-V4.1-Flash**——大多数场景和功能维护升级都以它为**核心骨架**；偶尔也会用其他模型，如 GLM 5.3 Flash、Hy4 Flash。高峰期积分消耗过快时曾临时换用 Hy4 Flash 完成部分修复，代码算法、识别规则与输出格式与此前一致，不影响安装包行为。

---

# 1.4.7.0（2026-11-15）

**中文** | [English](#1470)

更新级别：强烈建议（安卓用户务必更新）

> **一句话**：安卓扫描件「整份 0 检出」修好了；两端预览都能放大，放大后照样画框。

## 修复：安卓扫描件一个框都没有

- **根因**：识别网络逐帧输出字符索引，解码用 `-1` 表示「还没有上一个字符」，循环第一圈就把 `-1` 送进长度 6625 的字典查表，抛 `ArrayIndexOutOfBoundsException`；异常被上层当成「这页没有文字」吞掉，于是整份文档判空，界面还显示「没有识别到隐私信息」。
- Windows 端同一算法用 Python 写，`chars[-1]` 是合法负索引，所以只有安卓中招。
- **修法**：解码只接受 `> 0` 的索引；解码抽成纯函数 `ctcGroups`，新增 7 条单元测试盯死这个边界。
- 识别异常不再静默：原因写进界面提示与 logcat（`PdfMaskOcr`）。
- 检测框外扩改为分方向（横向照公式、纵向只压细长行），与 Windows 端逐行对齐。
- 前处理若把整页弄坏会自动退回原图重跑；前处理改用原始数组排序，去掉每格数千个临时对象。
- 真机验证（OPPO PGEM10 / Android 16，8 页扫描件）：**识别到 115–116 处**，此前恒为 0。

## 新增：预览缩放与平移（两端）

- **安卓**：双指捏合放大到 6 倍，两指一起移动看前后左右；单指长按后拖动仍是画框，坐标自动落回页面，放大不影响打码位置。
- **Windows**：`Ctrl` + 滚轮（或触摸板双指）缩放，放大后按住右键拖动平移；左键拖动仍是画框。
- 工作区提示条同步改成一句话：安卓「双指缩放/移动 · 长按拖动画框 · 双击取消」，Windows「拖动框选 · 双击取消 · Ctrl+滚轮缩放 · 右键平移」。

# 1.4.6.5（2026-11-15）

**中文** | [English](#unreleased-main)

更新级别：建议

> 版本号：**1.4.6.5**，只动第四位（小版本）。

> **一句话**：更新弹窗能翻旧账了——落后好几个版本时，可以一页一版地翻看每一版改了什么；但下载装的永远是最后那一版（最新版）。

## 这次加的是什么

以前只显示「最新一版」的说明。如果用户从 1.4.6.2 直接跳到 1.4.6.4，中间 1.4.6.3 改了什么、修了哪些问题，他根本看不到——那些修复也就等于没被读到。

现在只要比当前新的版本不止一个，弹窗里就变成**一页一版的说明浏览器**：

- 顶部先告诉你「共 N 个版本未更新（当前 vX → 最新 vY）」；
- 每页是那一版自己的摘要与条目，不会拿最新版的正文顶替；
- 页面顺序是「旧 → 新」，**默认停在最后一页（最新版）**；
- 滑动方向是刻意的相反逻辑：**向右滑 → 上一页（更早的版本）**，向左滑 → 下一页（更新的版本）；左右两个箭头与手势同向；
- 底部固定一行「下载目标始终是：最新版 vX」，并写明「翻到 v1.4.6.3 这一页点下载，装上的仍然是 v1.4.6.4」。

下载与安装目标与翻页完全解耦：按钮和链接取的永远是最大版本，翻到哪一页都不变。按钮文案也直接写出版本号（「立即更新到 v1.4.6.4」「用浏览器下载最新版 v1.4.6.4」），避免「我翻到 1.4.6.3，会不会装成它」的疑虑。

## 两端实现

- **Windows**：启动时的自动检查弹窗、设置里的手动检查框都支持（两处共用同一套渲染）；
- **安卓**：更新弹窗用可左右滑的分页，默认停在最新版那一页。

## 只落后一个版本时呢

和以前完全一样：平铺那一版的摘要和条目，没有翻页控件，也不显示「共 N 个版本未更新」。

## 对使用者的影响

多了一个翻页，其他一切不变；不更新的选项仍然在，下载目标反而更明确了。

---

# v1.4.6.4 版本说明（Windows + 安卓）

**中文** | [English](#v1464-release-notes-windows--android)

更新级别：建议

> 版本号：**1.4.6.4**，只动第四位（小版本）。

> **一句话**：住址不再漏打——乡村地址（乡镇村 + 门牌）、跨行折断的地址、被后半句挤掉的地址尾部，以及折行的银行卡号和手机号，现在都能认出来并打掉。

## 这次修的是什么

有人反馈「住址还是没打掉」。逐页复核后发现四类漏打，都是规则判据的边界问题，不是模型不行。

### 1. 乡村地址完全匹配不上

地址规则原来只认「路 / 街 / 道 / 巷 / 大道」后面的门牌。而「××省××市云冈区口泉乡某村门牌」是乡镇村后面直接跟门牌，一位都匹配不上，整句留在页面上。现在街道段同时接受乡、镇、村、屯、组、嘎查、苏木。

### 2. 跨行折断的地址，前半截不进规则

「住××省××市××区××路× / ××小区×号楼×单元××室」——本行没有门牌号，既不匹配、也触发不了「跨行承接」（承接的前提是本行已经认出地址并且顶到行尾）。新增「省 + 市 + 区县 + 路名」四段俱全时即使没有门牌也认，再由承接逻辑把下一行的门牌接上。

### 3. 地址尾部被切掉，或者吃进正文

- 「…9号楼2单元1301室」超过 30 字上限被切掉「1室」→ 上限放到 60 字；
- 「甲方将坐落于…62号的房屋出租给乙」会把后半句一起圈进来 → 右边界遇「的」或下一个字段名就收口；
- 「甲方将坐落于」里的「于」在第 6 位，原来只在前 6 字里找引导词 → 放宽到 12 字。

### 4. 标签后面不是地址也照打

「送达下列地址即为有效」「联系地址与联系方式均真实有效」这类句子原来被整段糊掉。现在地址值必须含行政区划、道路或门牌特征，且不能以虚词开头。

### 顺带补两个同类漏打

- **车牌**：「名下车辆（车牌号冀C·7D362）」原来完全没有规则。现在只在附近有「车辆 / 名下 / 行驶证」等归属语境时打码，避免把板书上随手记的编号也糊掉。
- **折行的号码**：19 位卡号被折成「…62170038 / 12045691285…」，11 位手机号断在「…159103748 / 26」，两段单看都不成立。现在按「本行顶到行尾 + 下行接着数字」拼接，校验形态后再打。

## 对使用者的影响

扫描件、拍照件里的住址和车牌覆盖明显变好；普通电子版 PDF 行为不变。Windows 与安卓的规则完全同步。

## 已知取舍

- 车牌需要「车辆 / 名下 / 行驶证」这类语境，单独一串车牌样式的编号不会打；
- 只有村名、没有任何行政区划前缀的片段（如「朱家村62号」）仍然不认；
- 正文提到的机构名（如「某银行网点」）会被当作地址打码——它同样能定位到人，属有意保留。

# v1.4.6.3 版本说明（Windows + 安卓）

**中文** | [English](#v1463-release-notes-windows--android)

更新级别：建议

> 版本号：**1.4.6.3**，只动第四位（小版本）。

> **一句话**：扫描件（灰字、泛黄纸底、一边亮一边暗）的漏检大幅收敛——身份证、手机号、邮箱、地址、姓名都能认出来并打掉，安卓端不再出现「整份文档 0 检出」。

## 这次修的是什么

这一版只动识别内核，界面和功能没变。起因是一份刻意刁难的扫描件：纸张泛黄、字是浅灰、
第八页还有台灯偏一侧导致的光照渐变。旧版 Windows 只认出零星几条，安卓端整份 0 检出。

### 三个通用缺陷

1. **长句整行被判死。** 检测框的置信度算的是「外接矩形内的平均概率」，而一整行长句的
   矩形里大半是字间空隙和行间空白，平均值被稀释到 0.25 上下，低于阈值 0.50，整条丢掉。
   表现就是「短的能检出、长句全漏」。改为只统计框内被判为文字的那些像素。
2. **外扩把邻行吞进来。** 检测框外扩是各向同性的：横向需要余量（否则行首尾的字被切掉），
   纵向却绝不能大——长行按公式会扩到 0.8 倍行高，直接盖住上下相邻行，识别出
   「楼2单元…楼2执行人…」这种半截串。改为横向照公式、纵向对细长行收紧到 0.12 倍行高。
3. **没有对比度与光照处理。** 字最暗 154、纸底 226，整页动态范围只有 62~76，检测网络
   大面积不激活。新增按页自适应的黑白场拉伸 + 网格纸底估计的光照压平，
   并带「动态范围本来就够就不动一个像素」的保护。

### 识别规则（两端同步）

- 身份证标签兜底放宽到 15~30 位整串（材料里确实存在 19~20 位的写法，旧规则一位都不匹配）；
- 新增「角色 + 姓名」：原告、被告、甲方、出租方、审判员、执行员……合同与法律文书
  通常不写「姓名：」，只靠角色指代当事人；
- 姓名改为「截尾」而不是整条丢弃，「马春梅上述…」这种写法现在也能打；
- 字段名后面的分隔符兼容逗号（OCR 常把冒号读成逗号）；
- 「出生日期」的「日」被认成「口/目」时仍能识别；
- 地址折行时，把下一行承接的门牌部分一并打码；
- 马赛克合并只认同行相邻，修掉「整段糊成一块灰砖」。

## 对使用者的影响

扫描件、拍照件的识别率明显变高，正常的电子版 PDF 行为不变。
安卓端若 OCR 初始化失败（模型没解压出来、内存不足），现在会明确提示原因，
而不是像以前那样静静返回「未发现敏感信息」。

---

# v1.4.6.2 版本说明（Windows + 安卓）

## 这一轮做了什么

以前两端共用一个版本号，带来两个麻烦：只改了安卓的文案，Windows 也得跟着升版本、把内容一字未变的
exe 重新打一遍再传一遍；只发了一端的版本，另一端偶尔会拿 Release 的版本号兜底，提示一条
**下载页里根本没有对应安装包**的假更新。

现在：

- **两端版本号各自独立**（Windows 看 `pdfmask.VERSION`，安卓看 `appVersionName`），允许不同；
- 判断要不要更新时，**只比本平台安装包文件名里的版本号**，另一端的包再新也不参与；
- 某个版本只给另一端发了包 → 对本平台就等于「没更新」，不再拿 tag 兜底；
  早期一个附件都没有的旧版本仍保留兜底，老用户查得到更新；
- 发版脚本加了 `--only exe|apk`：只发一端，误放了另一端的包会直接报错，不会偷偷传上去；
- 新增回归测试 `dev/test_platform_split.py`（6 个用例，已接进 CI），Python 与 Kotlin 两份实现都有覆盖。

## 对使用者的影响

界面、打码效果、识别规则**一点没变**。变化在「检查更新」：只提示本平台**真的有包**的版本，
不会再出现「提示有新版本、点进去却没有对应安装包」。从这一版起两端版本号可能不一样
（例如 Windows 停在 1.4.6、安卓到了 1.4.6.2），这是正常的。

---

# 1.4.7.1 (2026-11-16, English)

**Mosaic no longer blanks whole lines.** Character rectangles are now sized from the real glyph height instead of the full detection-line box, so neighbouring lines keep their gap and masks no longer cover the text above or below. Findings of different kinds are masked separately, which keeps labels such as "Applicant:", "Person subject to enforcement:" and "Email:" visible while the actual values stay covered. Masks follow the character positions instead of one fixed rectangle. Address fallback no longer treats "Party B" as an address, and a two-digit line fragment is no longer treated as a phone number. On Android, skew estimation was added before detection (the Windows side already had it).

**New: Box / Eraser mode toggle on both clients.** Both modes share the same drag gesture and loupe. The eraser restores only the pixels inside the small rectangle you draw — it never removes the marking box itself, so a prefix like "ID number:" can be brought back while the digits after it remain masked. Double-tap undoes the last erase.

## 1.4.7.2 (English)

**Model note.** DeepSeek-V4.1-Flash is the model we usually and mainly rely on — the core backbone for most scenarios and maintenance; other models such as GLM 5.3 Flash and Hy4 Flash are used occasionally. The note now appears in the About dialog on both platforms and in all shipped docs. The required attribution lines are unchanged.

**Gitee assets.** Gitee keeps installers for the latest and the previous release only (exe + apk + SHA256SUMS for both platforms); older releases are GitHub-only, with links in every release page and in the README. The Windows installer of the latest release is on Gitee too.

**Development model.** DeepSeek-V4.1-Flash is the model we usually and mainly rely on - the **core backbone** for most scenarios and maintenance; other models such as GLM 5.3 Flash and Hy4 Flash are used occasionally. Hy4 Flash helped with part of this release during peak hours when credits were consumed too fast. No change to the algorithm, rules or output format.

---

# Unreleased (main)

> **Version**: **1.4.6.5** — the fourth (small) slot. Windows + Android.

## What was added

The update dialog used to show only the newest version's notes. Someone jumping from
1.4.6.2 straight to 1.4.6.4 never saw what 1.4.6.3 changed — those fixes might as well
not have existed.

Now, whenever more than one version is newer than the installed one, the dialog becomes a
**page-per-version notes browser**:

- a header states "N versions behind (vX → vY)";
- each page carries that version's own summary and items — never the newest notes copied over;
- pages are ordered oldest → newest and **open on the last page (newest)**;
- swiping is deliberately reversed: **swipe right → previous page (older)**, swipe left →
  next page (newer); the two arrow buttons follow the same directions;
- a fixed footer reads "Download target is always vX (newest)" and spells out that tapping
  download while viewing v1.4.6.3 still installs v1.4.6.4.

The download target is fully decoupled from paging: buttons and links always use the highest
version. Buttons also carry the version number ("Update to v1.4.6.4"), so nobody has to wonder
whether they are about to install the page they happen to be looking at.

## Platforms

- **Windows**: both the startup check dialog and the manual check box (shared rendering);
- **Android**: a horizontally swipeable pager, opening on the newest page.

## When only one version is behind

Unchanged: a single flat block of notes, no pager, no "N versions behind" header.

---

# v1.4.6.4 Release Notes (Windows + Android)

> **Version**: **1.4.6.4** — the fourth (small) slot. Windows + Android, same rules.

## What was fixed

A user reported that addresses were still left readable. Page-by-page review found four
boundary problems in the rules (not the model):

1. **Rural addresses never matched.** The street segment only accepted 路 / 街 / 道 / 巷 / 大道
   followed by a house number. "××省××市云冈区口泉乡某村门牌" puts the number right
   after the township/village, so nothing matched and the whole address stayed on the page.
   The street segment now also accepts 乡 / 镇 / 村 / 屯 / 组 / 嘎查 / 苏木.
2. **Wrapped addresses were missed entirely.** "住××省××市××区××路× /
   ××小区×号楼×单元××室" has no house number on the first line, so it neither matched nor
   triggered the continuation rule. A province + city + district + road prefix is now accepted
   even without a house number, and the existing continuation logic picks up the next line.
3. **Address tails were cut or over-extended.** The 30-character tail limit chopped "1室" off
   "…9号楼2单元1301室" (now 60). "…62号的房屋出租给乙" dragged half a sentence in (now stops at
   的 or the next field label). The 于 in "甲方将坐落于" sits at position 6 and the lead-in
   search only looked at the first 6 characters (now 12).
4. **Labels that were not addresses were masked.** "送达下列地址即为有效" and "联系地址与联系方式
   均真实有效" used to be blurred as a block. An address value now has to contain a district,
   road or house-number feature and must not start with a function word.

Two related misses on the same page were fixed as well:

- **Plates**: "名下车辆（车牌号冀C·7D362）" had no rule at all. Plates are now masked when
  a 车辆 / 名下 / 行驶证 context is nearby, so a plate-shaped string scribbled on a whiteboard
  is not blurred.
- **Wrapped numbers**: a 19-digit card number split as "…62170038 / 12045691285…" and an
  11-digit phone split as "…159103748 / 26" are now joined when the first line ends at the
  margin and the next starts with digits, then validated before masking.

## Impact

Addresses and plates in scans and photos are covered much better; ordinary digital PDFs
behave exactly as before. Windows and Android share the same rules.

---

# v1.4.6.3 Release Notes (Windows + Android)

> **Version**: **1.4.6.3** — the fourth (small) slot.

> **In one line**: Scanned documents (grey text on yellowed paper, uneven lighting) are now
> read properly — ID numbers, phone numbers, e-mails, addresses and names all get detected
> and masked, and Android no longer reports "nothing found" for the whole file.

## What was fixed

This release only touches the recognition core; the interface is unchanged. The trigger was a
deliberately nasty scan: yellowed paper, light-grey text, and a lamp shining from one side on
page 8. The previous build caught a handful of items on Windows and **zero** on Android.

1. **Whole long lines were being rejected.** The box score was the mean probability over the
   bounding rectangle, which for a full-width line is mostly gaps between characters and
   blank space between lines — diluted to about 0.25, below the 0.50 threshold, so the entire
   line was dropped. The score now only averages pixels actually classified as text.
2. **Unclip swallowed neighbouring lines.** The expansion was isotropic: horizontally it is
   needed (otherwise the first/last glyph gets cut), vertically it must stay small — for a long
   line the formula expands to 0.8× line height and pulls the lines above and below into the
   crop, producing half-merged strings. Horizontal expansion now follows the formula, vertical
   expansion is capped at 0.12× line height for wide boxes.
3. **No contrast or illumination handling at all.** With ink at 154 and paper at 226 the page
   spans only 62–76 grey levels, so the detector barely fires. Added per-page black/white point
   normalisation plus grid-based paper-field flattening, both guarded so that a page with normal
   contrast is left pixel-for-pixel untouched.

## Rule changes (both platforms)

- The ID-number label fallback now accepts the whole 15–30 digit run (materials really do
  contain 19–20 digit numbers, which the old boundary assertions never matched);
- New "role + name" rule: plaintiff, defendant, party A, lessor, judge, clerk… — contracts and
  court documents rarely write "Name:", they refer to people by role;
- Names are trimmed instead of discarded, so "Ma Chunmei the aforementioned…" is masked too;
- Field separators accept a comma (OCR often reads the colon as one);
- "Date of birth" is still recognised when 日 is misread as 口/目;
- When an address wraps, the house-number fragment on the next line is masked as well;
- Rectangle merging only joins neighbours on the same line, fixing giant grey slabs.

## Impact

Scanned and photographed documents are noticeably better covered; ordinary digital PDFs behave
exactly as before. On Android, a failed OCR initialisation is now reported with a reason instead
of silently returning "no sensitive information".

---

# v1.4.6.2 Release Notes (Windows + Android)

> **In one line**: Windows and Android no longer share a version number, so shipping one
> platform no longer forces a rebuild of the other, and a Windows-only release can no longer
> show Android users an update with no APK behind it.

## What changed

- Each platform owns its version number (`pdfmask.VERSION` for Windows, `appVersionName` for
  Android) and they may differ;
- The updater compares **only the version embedded in this platform's own package filename**;
- A release that ships only the other platform's package counts as "no update" here — the tag
  is no longer used as a fallback in that case (releases with no attachments at all still fall
  back, so old installs can still find an update);
- `publish_github_release.py --only exe|apk` refuses to upload the other platform's package;
- New regression suite `dev/test_platform_split.py` (6 cases, wired into CI), covering both the
  Python and the Kotlin implementations.

## What it means for users

Nothing changes in the UI, masking quality or detection rules. The update check simply only
reports versions that actually have a package for your platform.

---

# v1.4.6.1 版本说明（Windows + 安卓）

**中文** | [English](#v1461-release-notes-windows--android)

更新级别：建议（主要是扫描件识别准确率；另把版本号格式改成四段）

> 版本号：**1.4.6.1**。这一版只动**第四位**——它是「小版本」，日常修缺陷、改文案、补文档就动它。
> 从这一版起版本号统一写成四段 `主.次.修订.小版本`：越靠右越细、动得越勤；
> 第三位才是「大版本」（成体系的新能力，如 v1.4.6 的扫描件 OCR），
> 第二位留给多项大改合并发布，第一位要等整代翻新。规则见 `CONTRIBUTING.md` 第 4 节。

> **一句话**：拿 8 页不同类型单据当刁难文档压测扫描件，暴露出 6 处识别缺陷，全部修掉；刁难文档 4.0 现在 86 条真值全过。

## 这一轮做了什么

新增 **刁难文档 4.0**：8 页不同类型单据（简历 / 租房合同 / 门诊病历 / 银行对账单 /
快递面单 / 会议通知 / 理赔申请 / 家长登记），纯文字段落、不打表格，每页多人多号码，
整页渲染成 260~300 dpi 灰度图并叠加倾斜、噪点、光照不均与 JPEG 痕迹，
**成品 PDF 里没有一行文字层**。

验收脚本 `dev/test_hard4.py` 只下发命令，识别与打码全部由程序完成，判定分三层：
漏检（认不出）、泄漏（打码后还读得出）、误伤（业务数据被打）。首次运行结果：
**87 条真值里 43 条漏检、4 条泄漏**——问题不在规则，而在扫描件的图像处理。

## 另外：两端版本号不再互相拖累（Windows + 安卓）

以前 Windows 和安卓共用一个版本号，带来两个麻烦：只改了安卓的文案，Windows 也得把
73MB 的 exe 重打重传一遍；只发一端的版本，另一端的「检查更新」偶尔会拿 tag 版本兜底，
提示一条**下载页里根本没有对应安装包**的假更新。

现在两端版本号各自独立（`pdfmask.VERSION` 归 Windows，`appVersionName` 归安卓），
判断要不要更新时**只比自己安装包文件名里的版本号**；某个 Release 只给另一端发了包，
对本平台就等于「没更新」。只发一端时用 `dev/publish_github_release.py --only exe|apk`，
另一端的包不会被误传。回归测试 `dev/test_platform_split.py`（CI 已接入）守住这条。

## 修掉的六个缺陷

| 缺陷 | 现象 | 修法 |
| --- | --- | --- |
| 倾斜未校正 | 0.9 度倾斜，15 行只认出 5 行 | 检测前用水平投影方差估角并摆正（误差 < 0.1 度） |
| 渲染分辨率固定 180 dpi | 300 dpi 扫描件被降采样，末位数字丢失 | 按页面图片实际像素密度自适应，最高 300 dpi |
| 单行宽度上限 1280 | 一行同时有手机号和邮箱时，号码被压变形 | 上限提到 2560 |
| 检测框外扩 0.45 倍字高 | `139-1111-2222` 读成 `139-1111-222` | 外扩提到 0.85 倍字高（两端同步） |
| 号码少一位就整条不认 | 标签明明写着「手机」，号码差一位就漏 | 新增标签兜底：手机/联系电话后 9~12 位数字形态一律按手机号打 |
| 姓名标签被字段名污染 | `派件员:某派件员工号8823` 整段判成姓名不合法 | 在「工号/手机/电话…」处截断再判断 |

另外补了「邮箱」标签兜底（域名被认丢一个点 `example.cn → example.n` 时仍整段打），
以及 `寄件人 / 派件员 / 接收人 / 受益人 / 监护人 / 接送人 / 学生姓名` 等 13 个姓名标签。

## 结果

- 刁难文档 4.0：**86 条真值全过（漏检 0 / 泄漏 0 / 误伤 0）**，单页 1.0~1.4 秒
- 原有 15 项自检全部仍通过（规则改动没有带出误报）
- 安卓端规则表同步改完，`compileDebugKotlin` 与 `testDebugUnitTest` 通过

## 文档补充

- **安卓更新弹窗常驻一块「侧载安装提示」**（`ui/UpdateNotes.kt` 的 `InstallHint()`，中英双语）：
  勾选「已知悉应用风险」→ 仍然安装即可，并说明这是国内四大厂 2026 年 11 月起的校验、
  不是包坏了、每次更新都会再提示。与发布正文是否为空无关，永远显示——用户点「下载」前
  唯一一定会看到的位置就是这里。
- **README 开头新增三段说明**（中英双语）：① 为什么会弹「开发者身份未验证」——四家 ADV 需本人身份证、
  实名银行卡与人脸活体，作者未成年、拿不到本人实名的银行卡，因此无法完成，提示会一直存在但不阻止安装；
  ② 为什么会提示「信息将被第三方收集」——系统安装器对所有非商店来源包的模板文案，本程序没有第三方 SDK；
  ③ 唯一的联网权限是自动/手动检查更新，只连 Gitee 与 GitHub 两个仓库，不上传任何文件或个人信息。
- **README 章节顺序调整**：把「界面」整节移到「打码效果演示」之后（先看效果、再看界面），只搬位置，
  正文一字未改，英文半边同步。隐私说明补了「没有第三方 SDK」「联网只到两个域名」两条。
- **新写 `release/v1.4.6.1/RELEASE-NOTES.md`**：开头先放同样三段说明，再列本版改动；
  `release/v1.4.6/RELEASE-NOTES.md` 也补了这三段（该版本仍是当前下载页）。
- 安卓安装说明与常见问题新增 **ADV「未验证应用提醒」** 与**「信息将被第三方收集」**两条问答，
  并写了「把安装包发给别人时该一起说什么」。
- `docs/06` 发布清单新增一条：Release 正文必须带同一段说明，应用内与发布页两处都要有。
- 新增 `dev/sign_adv_empty_apk.py`：用发版密钥给平台的「含签名 APK 空包」签名，
  并核对指纹与正式发版 apk 一致（ADV 应用验证用；本项目暂未做验证）。
- 自检新增第 18 项：README 中英、常见问题、应用内弹窗四处提示缺一即报错，
  防止以后改文档/改界面时把它抹掉。

## 已知取舍

- 座机一律打码，包括单位总机——宁可多糊一块，不去猜「是不是私人号码」
- 低分辨率（< 200 dpi）下，一长串相同数字（`13655556666`）仍可能被并成更少的位，
  建议用 300 dpi 扫描，并核对识别结果
- **安卓端尚未做倾斜校正**：本机没有 arm64 设备可验证，先只在 Windows 端上线，
  真机验证过再补，避免把没验证过的几何变换塞进安卓

---

# v1.4.6.1 Release Notes (Windows + Android)

> **Version**: **1.4.6.1**. This release only moves the **fourth part** — the "small" slot
> used for everyday fixes, wording and docs. Versions are now four parts
> (`major.minor.feature.small`): the further right, the finer and the more often it moves.
> The third part is for a "big" release (a whole new capability, such as the scanned-PDF OCR
> in v1.4.6), the second for several big changes shipped together, and the first only when a
> generation turns over.

> **One line**: An 8-page adversarial scan suite exposed six OCR defects — all fixed; 86/86 expected values now pass.

New adversarial set (`dev/make_hard4_pdf.py`): eight realistic single-sided documents
(resume, lease, clinic record, bank statement, waybill, meeting notice, insurance claim,
parent registration), plain prose, several people and numbers per page, rendered to
260–300 dpi grayscale with skew, noise, uneven lighting and JPEG artefacts — **no text
layer at all**. `dev/test_hard4.py` only issues commands; detection and redaction are done
by the program itself, and each case is judged on three axes: missed, leaked, over-redacted.

Fixed: skew correction before detection (0.9° used to cost 10 of 15 lines), adaptive
render DPI (up to 300 dpi instead of a fixed 180), per-line width cap 1280 → 2560,
box padding 0.45 → 0.85 em, label-based fallbacks for phone/email when OCR drops a
character, and name-value truncation at the next field name. Android rule tables updated
in step; Kotlin compiles and unit tests pass. Skew correction is Windows-only for now —
no arm64 device here to verify it on.

Docs: the Android install guide and FAQ now cover the **ADV "unverified developer"
prompt** (the sideload identity check OPPO / vivo / Xiaomi / HONOR started on 9 Nov 2026):
tick "I understand the risk", tap "Install anyway", plus the two reasons the button can
stay greyed out. On the mainland it is a warning only — no 24-hour wait. New helper
`dev/sign_adv_empty_apk.py` signs the platform's empty verification package with the
release key and checks the fingerprint matches the shipped apk. The in-app update dialog
now carries the same instruction permanently (`InstallHint()` in `UpdateNotes.kt`), and
self-check item 18 fails if any of the four places loses that wording.

---

# v1.4.6 版本说明（Windows + 安卓）

**中文** | [English](#v146-release-notes-windows--android)

更新级别：强烈建议

> **一句话**：扫描件、拍照件、截图型 PDF 现在也能自动打码了——文字识别完全在本机跑，不联网、不上传；代价是安装包变大（Windows 73 MB、安卓 47 MB）。

这一版是功能上的一次大跨步：把上一版还明写着「不支持扫描件 PDF」的那道墙拆掉了。以前只有带文字层的 PDF 能自动识别，扫描件只能一页一页手动画框，页数一多就不现实。现在扫描件会先用本机 OCR 把字读出来，再走完全一样的识别规则。**多了一个能力，没有多一次联网。**

---

## 1. 新增：没有文字层的 PDF 也能自动打码（Windows + 安卓）

**原来的限制**：工具靠读 PDF 里的文字层拿到每个字的精确坐标，再把命中处抹掉。扫描件、手机拍照转的 PDF、图片拼成的 PDF 只有一张张图，没有文字层，一个坐标都拿不到，所以只能手动画框。顶部那个红色小标签「不支持扫描件 PDF」，说的就是这件事。

**现在的做法**：走本地文字识别（OCR）。

1. 把页面渲染成图（约 180 dpi），交给检测模型找出一行行文字的位置；
2. 再交给识别模型把每行读成文字；
3. **关键一步**：识别模型吐出来的不只是一行字，还带着「这一行里第几个字占横向的哪一段」。把它换算回页面坐标，就得到**每个字自己的矩形**——和读文字层拿到的东西一模一样；
4. 后面完全不用改：号码、姓名、地址那 700 多行识别规则原样跑，命中就打码。所以扫描件和文字层 PDF 的行为、界面、结果都一致。

**为什么强调「每个字」**：很多 OCR 只给「这一行在这里」一个大框。可打码要知道的是「18 位身份证号是这行的第 3 个字到第 20 个字」——只有一个大框就只能整行糊掉，旁边该看清的合同金额也一起没了。这一步是整件事能不能成立的关键。

**模型与体积**：用的是 PP-OCRv4 mobile 的检测 + 识别两个小模型（4.7 MB + 10.9 MB），纯 CPU 跑，不需要独立显卡。没有引入 OpenCV（连通域那点活自己用 numpy 写了），少带了约 40 MB。

**速度**（普通四核，未做任何针对性优化）：

- 模型首次加载 0.55 秒（启动后空闲时预加载，点下去不卡）；
- 单页识别 0.8–1.3 秒。10 页扫描件十几秒，可以接受。

**准确率**（A4 表单 11 行，200 dpi 扫描，文字层字符数为 0）：

- 11 行文字**全部读对**，含 18 位身份证号、19 位银行卡号、邮箱、地址、日期；
- 该打的 8 处敏感信息**全部打上**，该留的（会议日期、合同金额）**一处没误打**；
- 打码后再跑一遍 OCR 复核：5 类号码全部读不出来，该保留的仍然可读。

**什么时候才会用到 OCR**：不是每页都跑。只有「这页几乎没字（少于 24 个字符）」，或者「有字但很少、同时整页被图片盖住一半以上」才走 OCR。纯文字 PDF 一个模型都不加载，速度和以前完全一样。

## 2. 修复：全角数字、全角字母一直漏检（Windows + 安卓）

**现象**：从别处拷来的一段文字里，手机号打不出来。看着是 `１３８００１３８０００`，和普通数字长得几乎一样。

**原因**：这是「全角」字符，编码和普通数字（半角）不是同一个。识别规则里按数字匹配的模式认不出它，整串就跳过了。这个缺陷在文字层路径里一直存在，不是这版引入的——只是以前很少有人碰到全角内容。

**改法**：所有从 PDF 读出来的字符，先统一折成半角再进识别（`０-９`→`0-9`，`Ａ-Ｚ`→`A-Z`，全角空格→半角）。一个字符换一个字符，不改变字数，所以坐标不会错位。OCR 出来的字也走同一道折换——识别模型本身也常把数字认成全角。

## 3. 界面：从「不支持扫描件」改成「支持扫描件」（Windows + 安卓）

- 顶部那个红色小标签换成绿色「支持扫描件」，悬停解释改成「会自动用本地 OCR 识别（离线运行、不联网）；识别不到时可手工框选」；
- 副标题「扫描件可用「框选手动打码」」→「扫描件自动识别 · 也可手动框选」；
- 打开文件后的提示分四种情况，不再一律说「没法识别」：全部识别成功 / 部分页没认出 / 一页都没认出 / 这个安装包没带 OCR 组件；
- 翻页栏会写「OCR 已识别」还是「无文字层」，一眼能看出这页结果是怎么来的。

## 4. 降级：缺组件时自动退回手动框选，不会崩（Windows + 安卓）

OCR 是软依赖。模型文件缺失、或者运行库装不上时，程序照常启动、照常处理文字层 PDF，扫描件退回手动框选，并在提示里说明原因——不会「点开就报错」，也不会「悄悄什么都不做」。

另外留了一个开关：Windows 端设了环境变量 `PDFMASK_NO_OCR=1` 就完全不加载 OCR（比如在很老的机器上想换回原来的轻量行为）。

## 5. 工程：打包踩到一个很隐蔽的坑（Windows）

打出来的 exe 一打开就消失，命令行跑直接退出、没有任何报错。

查了很久才定位到：打包时从 Python 目录顺手捞了一个很旧的 C++ 运行库（14.26），而 OCR 的推理库要求 14.4 以上，版本对不上就**直接崩，连异常都抛不出来**。现在打包脚本会把系统里较新的那份 DLL 换进去，构建文档里也把这条写成了必看提示。

## 6. 工程：模型首次使用时复制到应用私有目录（安卓）

安卓的安装包本身是压缩包，而推理库只认磁盘上的文件路径，所以模型不能直接从安装包里读。做法是第一次真正用到识别时，把两个模型（约 15 MB）从安装包解到应用私有目录，之后一直复用。

这意味着：**首次处理扫描件会多花一两秒**，并且应用会额外占用约 15 MB 存储（卸载时一并清掉）。模型文件本身在安装包里是「不压缩」存的，否则每次解压要多花几百毫秒。

## 7. 工程与许可：自检新增一项，开源义务补齐（Windows + 安卓）

- `dev/selfcheck.py` 加第 15 项：造一份没有文字层的表单，跑完整链路（识别 → 打码 → 再识别复核），15 项全过；
- 新增 `dev/test_ocr.py`（造样张）与 `dev/test_ocr_redact.py`（端到端）；
- OCR 模型与推理库分别是 Apache-2.0 / MIT，都可以并入本项目的 AGPL-3.0。许可原文、模型出处与 SHA-256 放在 `assets/ocr/`，`NOTICE.md` 与 `README` 的依赖表新增一节说明；模型权重未做任何改动。

## 8. 已知限制（新增两条）

- **OCR 不是万能的**：手写体、严重倾斜、褶皱、极低分辨率（比如 72 dpi 的传真件）可能认不出或认错。认错就会漏打——扫描件处理完**请顺手核对一遍**，界面也会提示这一点；
- **只对「几乎没字」的页面启用**：一页里既有文字层又贴了一张扫描图（比如合同正文里插了一张证件扫描），那一页不会走 OCR，仍然需要手动画框；
- 以下两条是原有的，没变：安卓端输出仍是整页图片（打码后不能搜索、不能复制文字）；注释是整块盖掉的。

## 9. 下载

这一版 Windows 从 36.7 MB 涨到 **73.2 MB**，安卓从 14.9 MB 涨到 46.8 MB——增加的几乎就是那两个模型（14.9 MB）和各平台的推理库（安卓约 18.5 MB）。这是「本地离线识别」绕不开的成本，换来的是**不联网、不上传**。如果这个体积不能接受，可以用 `PDFMASK_NO_OCR=1` 跑回旧行为。

- Windows：`PDFPrivacyMasker-1.4.6.exe`（免安装，双击即用）
- 安卓：`PDFPrivacyMasker-1.4.6-arm64.apk`（arm64-v8a，Android 8.0+）
- 校验和：`SHA256SUMS.txt`

升级不用卸载旧版，直接覆盖安装即可。第一次处理扫描件会多等一两秒（模型要读进内存），之后每页 1 秒左右。

---

# v1.4.6 Release Notes (Windows + Android)

[中文](#v146-版本说明windows--安卓) | **English**

Update level: strongly suggested

> **In one line**: scanned, photographed and image-only PDFs can now be masked automatically — recognition runs entirely on your machine, with no network and no uploads; the cost is a bigger installer (73 MB on Windows, 47 MB on Android).

This is a large step for the tool: it removes the "no scanned PDFs" wall that the previous version still advertised. Only PDFs with a text layer could be checked automatically; a scan meant drawing every box by hand, which does not scale past a few pages. Scans are now read with a local OCR pass and then go through exactly the same detection rules. **One more capability, not one more network call.**

---

## 1. New: PDFs without a text layer can be masked automatically (Windows + Android)

**The old limit**: the tool read the PDF's text layer to get the exact coordinate of every character, then removed the hits. A scan, a phone photo turned into a PDF, or a PDF assembled from images is just pictures — no text layer, no coordinates — so manual boxes were the only option. The small red "no scanned PDFs" label at the top referred to exactly this.

**What it does now**: a local OCR pass.

1. The page is rendered to an image (about 180 dpi) and a detection model finds each line of text;
2. A recognition model then reads every line;
3. **The key step**: the recogniser does not just return a line of text — it also carries "which horizontal slice of the line each character occupies". Mapped back to page coordinates, that gives **a rectangle per character**, identical to what the text layer provides;
4. Nothing downstream changes: the 700-odd rules for numbers, names and addresses run as-is. Scans therefore behave, look and mask exactly like text-layer PDFs.

**Why "per character" matters**: most OCR returns one big box per line. Masking needs to know that an 18-digit ID is characters 3–20 of that line. With one big box, the whole line has to be blacked out — and the contract amount next to it goes with it. This step is what makes the feature possible at all.

**Models and size**: the PP-OCRv4 mobile detection and recognition pair (4.7 MB + 10.9 MB), CPU only, no discrete GPU required. OpenCV is not used — the connected-component work is done with numpy instead, saving roughly 40 MB.

**Speed** (ordinary quad-core, no tuned build):

- First model load: 0.55 s (pre-loaded while idle after launch, so clicking feels instant);
- About 0.8–1.3 s per page. Ten scanned pages take a dozen seconds, which is acceptable.

**Accuracy** (A4 form, 11 lines, 200 dpi scan, exactly 0 characters in the text layer):

- All 11 lines read **correctly**, including an 18-digit ID, a 19-digit bank card, an e-mail address, a street address and dates;
- All 8 sensitive items that should be masked **were masked**; the ones that should stay (meeting date, contract amount) were **not touched**;
- Re-running OCR on the masked output: none of the five number types can be read any more, while everything meant to stay is still legible.

**When OCR is used at all**: not on every page. Only when a page has almost no text (fewer than 24 characters), or has very little text *and* is more than half covered by images. A pure text PDF never loads a model, so its speed is unchanged.

## 2. Fixed: full-width digits and letters were missed (Windows + Android)

**Symptom**: a phone number copied in from elsewhere was not detected. It looks like `１３８００１３８０００` — visually almost identical to ordinary digits.

**Cause**: these are "full-width" characters with different code points from ordinary (half-width) digits. The digit patterns in the rules do not match them, so the whole run is skipped. The defect has always existed on the text-layer path; this release did not introduce it — full-width content is simply rare.

**Fix**: every character read from the PDF is folded to half-width before detection (`０-９`→`0-9`, `Ａ-Ｚ`→`A-Z`, ideographic space → space). One character maps to one character, so no coordinates shift. OCR output goes through the same fold — the recogniser itself frequently returns full-width digits.

## 3. UI: from "no scanned PDFs" to "scans supported" (Windows + Android)

- The small red label is now a green "scans supported", with the tooltip reading "read automatically with local OCR (offline, nothing uploaded); fall back to manual boxes if needed";
- The subtitle changed from "use the manual box tool for scans" to "scans read automatically · manual box too";
- The notice after opening a file now has four cases instead of one blanket "cannot be detected": all pages read / some pages not read / nothing read / this build has no OCR component;
- The page bar shows either "OCR read" or "no text layer", so it is obvious where the results came from.

## 4. Graceful degradation: missing components fall back to manual boxes (Windows + Android)

OCR is a soft dependency. If the model files are missing or the runtime cannot load, the app still starts, still handles text-layer PDFs, and falls back to manual boxes for scans with an explanation — it never fails to open, and never silently does nothing.

There is also a switch: on Windows, setting `PDFMASK_NO_OCR=1` disables OCR entirely (useful on very old machines if you want the previous lightweight behaviour).

## 5. Engineering: a very well-hidden packaging trap (Windows)

The built exe vanished on launch — from a terminal it exited immediately with no message at all.

It took a while to pin down: packaging pulled a very old C++ runtime (14.26) out of the Python directory, while the OCR runtime requires 14.4 or newer. A version mismatch like that **crashes outright, without even raising an exception**. The build script now substitutes the newer DLL from the system, and the build documentation lists this as a must-read warning.

## 6. Engineering: models are copied to private storage on first use (Android)

An APK is a compressed archive, and the runtime only accepts real file paths, so models cannot be read straight out of the package. The first time recognition is actually needed, the two models (about 15 MB) are unpacked from the package into the app's private directory and reused from then on.

That means **the first scan costs an extra second or two**, and the app takes about 15 MB more storage (removed on uninstall). The model files are stored uncompressed inside the APK — compressing them would add several hundred milliseconds of decompression every time.

## 7. Engineering and licensing: one more self-check, obligations covered (Windows + Android)

- `dev/selfcheck.py` gained step 15: build a form with no text layer and run the whole chain (recognise → mask → recognise again). All 15 steps pass;
- New `dev/test_ocr.py` (sample generator) and `dev/test_ocr_redact.py` (end to end);
- The OCR models and runtime are Apache-2.0 / MIT, both compatible with this project's AGPL-3.0. Licence texts, model provenance and SHA-256 live in `assets/ocr/`, and `NOTICE.md` plus the dependency table in `README` have a new entry. The model weights were not modified in any way.

## 8. Known limitations (two new ones)

- **OCR is not magic**: handwriting, heavy skew, folds and very low resolution (a 72 dpi fax, say) may be missed or misread. A misread means a missed mask — so **please glance over the result** after processing a scan. The UI says so too;
- **Only enabled on pages with almost no text**: a page that has a text layer *and* a pasted scan (a contract with an ID scan dropped in, for instance) will not use OCR. Manual boxes are still needed there;
- The following two are unchanged: Android output is still full-page images (not searchable, text not copyable); annotations are covered whole.

## 9. Downloads

Windows grew from 36.7 MB to **73.2 MB**, and Android grew from 14.9 MB to 46.8 MB. Nearly all of the increase is the two models (14.9 MB) plus the runtime for each platform (about 18.5 MB on Android). That is the unavoidable cost of local, offline recognition — and it buys **no network, no uploads**. If the size is a problem, `PDFMASK_NO_OCR=1` restores the old behaviour.

- Windows: `PDFPrivacyMasker-1.4.6.exe` (portable, no install)
- Android: `PDFPrivacyMasker-1.4.6-arm64.apk` (arm64-v8a, Android 8.0+)
- Checksums: `SHA256SUMS.txt`

Install straight over the previous version. The first scan takes an extra second or two while the models load, then about a second per page.

---

# v1.4.5 版本说明（Windows + 安卓）

**中文** | [English](#v145-release-notes-windows--android)

更新级别：建议

> **一句话**：安卓更新不再下成「.apk.zip」；默认更新源稳定走 Gitee，只有明显海外环境才用 GitHub；返回手势先问一句，能先保存再走。

这一版修的都是「用着用着才撞上」的问题：更新下载下来的安装包被浏览器加了个 `.zip`；明明默认 Gitee，更新却跑到 GitHub 去读；还有全面屏手势往边上一滑，应用直接没了，刚框好还没保存的东西全丢。三条都在这版里堵住了。

---

## 1. 修复：安卓更新下到的包变成「.apk.zip」，装不上（安卓）

**现象**：在应用里点「立即更新」，跳去浏览器下载，下载完文件名变成 `PDFPrivacyMasker-1.4.4-arm64.apk.zip`，点开装不了；而去发布页手动点下载又是正常的 `.apk`。

**原因不在文件本身**。Gitee 的附件 CDN 对 `.apk` 返回的类型是 `application/zip`（同一个仓库的 `.exe` 返回的是 `application/vnd.microsoft.portable-executable`，是正常的）。APK 本来就是 zip 容器，字节完全一致，只是类型标注错了；浏览器按类型命名，就给它补了一个 `.zip`。这是服务器端的类型标注问题，客户端改不了。

**改法**：不再把安装包交给浏览器。

1. 应用自己下载到应用缓存目录，文件名由我们自己定，永远是 `.apk`；
2. 下完先核对四件事：头 4 字节是 `PK`、大小和服务器给的一致、包名是 `com.neurotracee.pdfmask`、版本号等于这次要装的版本——任何一项不对就当失败处理，绝不让用户去装一个看不懂的文件；
3. 校验通过后交给系统安装器，系统会再问一次「是否安装」，你不点就不会装；
4. 装完或取消后缓存的安装包会被清掉。

浏览器那条路还留着（「用浏览器下载」），万一应用内下载被网络拦了还能走，旁边写明了「文件末尾被加了 .zip 就把 .zip 去掉」。

因为多了这一步，安卓端新增了一个「安装应用」权限（`REQUEST_INSTALL_PACKAGES`），只用于把下载好的新版本交给系统安装器，不联网、不读任何文件。清单里的权限说明已同步更新。

## 2. 修复：默认更新源会莫名其妙跑到 GitHub（Windows + 安卓）

**现象**：明明没手动选过 GitHub，默认就是 Gitee，但启动时的更新检查却从 GitHub 读；把窗口关掉再看，又变回 Gitee 了。

**有两个原因，都在判断逻辑上**：

- 判断「该不该用 Gitee」时把**界面语言**当成了「用户人在哪里」——界面切成英文就判定为海外，直接去 GitHub。可用户只是换了个界面语言。
- 安卓端每次调用都现读进程默认的语言环境。这个值在应用刚启动、系统配置还没应用时可能还是英文，界面渲染完之后才变成中文，于是同一个「自动」在启动那一刻判成 GitHub，过一会儿又变回 Gitee——就是用户看到的「一进来 GitHub、关掉窗口又 Gitee」。

**改法**：

- 判断只看系统本身，**界面语言不再参与**；
- 启动时算一次就固定下来，全程一致，不再抖动；
- 规则改成：中文系统 → Gitee；语言不是中文但时区在东八区（中国大陆、中国港澳台、新加坡等）→ 仍然 Gitee；只有「语言不是中文 + 时区也不在东八区」这种明确的海外环境才用 GitHub；任何一项取不到，一律按 Gitee 兜底；
- 单个通道的超时从 8 秒放宽到 10 秒（安卓 10 / 12 秒）：移动网络首包稍慢就会被判死，一超时就静默换下一个通道，用户只看到来源莫名其妙变了；
- 真的发生自动换源时，界面上会写明「Gitee 这次没连上，已经自动改用 GitHub」，不再让人猜。

`dev/test_source_pick.py` 把这几条规则钉成了用例（含「界面语言是英文也不该把中文用户赶到 GitHub」），并进了主自检第 14 项。

## 3. 新增：安卓按返回 / 左右滑手势，先问一句再离开（安卓）

**现象**：文件已经选好、框也画好了，手一滑从屏幕边缘返回，应用直接退到桌面——没保存的东西全没了，也没有任何挽回的机会。

**改法**：工作区里还有文件时，返回键和全面屏手势都会被接住，弹一个小窗口，给三个出口：

- **继续编辑**（主按钮，默认最安全）；
- **保存后离开**：只有已经打出结果时才出现，存完再回主页；
- **直接离开**：回到应用主页（不是杀进程），随时能重新选文件。

按返回不再等于「退出应用」：第一下返回是回主页，在主页再返回才是退出。

## 4. 改进：Windows 关标签页前也会提醒（Windows）

Windows 版是本地页面 + 默认浏览器，没有原生窗口可以拦，所以用的是浏览器唯一允许的方式：工作区里开着文件时，关标签页或刷新会先弹浏览器的「确定要离开吗」。文案由浏览器决定、改不了，但足够避免手一滑把刚框好的选区关掉。

另外，Windows 端的更新弹窗也补上了「本次从 Gitee / GitHub 读取」以及自动换源的说明。

## 5. 工程：自检新增默认更新源回归

- 新增 `dev/test_source_pick.py`：中文系统、非中文但东八区、明确海外、环境取不到、界面语言干扰、手动指定优先级，六组用例；
- 接进 `dev/selfcheck.py` 第 14 项，和前面的正文解析、注释/书签回归一起跑；
- 顺带把 `UPDATE_TIMEOUT` 的注释写清楚，说明为什么是 10 秒。

## 6. 已知限制（未变）

- 安卓端的输出仍是整页图片（JPEG 重绘再组装），打码后不能搜索、不能复制文字，体积通常更大；Windows 版保留矢量版面，只抹掉命中处的文字层。
- 注释是整块盖掉的：一条注释里既有敏感内容又有需要保留的说明时，整条都会没。

## 7. 下载

- Windows：`PDFPrivacyMasker-1.4.5.exe`（免安装，双击即用）
- 安卓：`PDFPrivacyMasker-1.4.5-arm64.apk`（arm64-v8a，Android 8.0+）
- 校验和：`SHA256SUMS.txt`

升级不用卸载旧版，直接覆盖安装即可。**安卓从 v1.4.3 / v1.4.4 升上来时**，如果下载到的文件名末尾被加了 `.zip`，那是旧版本还在走浏览器下载，把结尾的 `.zip` 去掉就能安装；装上这一版之后就不会再出现了。

---

# v1.4.5 Release Notes (Windows + Android)

[中文](#v145-版本说明windows--安卓) | **English**

Update level: suggested

> **In one line**: Android updates no longer arrive as “.apk.zip”; Gitee stays the default update source; the back gesture now asks before discarding unsaved work.

Everything fixed here is something you only hit after using the app for a while: the downloaded installer picked up a `.zip` suffix, updates went to GitHub even though Gitee is the default, and a swipe from the screen edge closed the app with unsaved work still in it. All three are closed in this build.

---

## 1. Fixed: Android downloads arrived as “.apk.zip” and would not install (Android)

**Symptom**: tapping “Update now” opened a browser, and the downloaded file was named `PDFPrivacyMasker-1.4.4-arm64.apk.zip` — uninstallable. Downloading the same file from the release page by hand produced a normal `.apk`.

**The file was never the problem.** Gitee's attachment CDN serves `.apk` with the type `application/zip` (the same repository's `.exe` comes back as `application/vnd.microsoft.portable-executable`, which is correct). An APK is a zip container, so the bytes are identical — only the type label is wrong, and browsers name the file after the type. That is a server-side labelling problem the client cannot fix.

**Fix**: stop handing the download to the browser.

1. The app downloads the file itself into its own cache directory and names it, so the extension is always `.apk`;
2. Four checks before anything is installed: the first four bytes are `PK`, the byte count matches the server's, the package name is `com.neurotracee.pdfmask`, and the version equals the one being installed. Any mismatch is treated as a failure — never ask the user to install an unknown file;
3. The system installer then asks you to confirm; nothing installs unless you tap it;
4. The cached installer is removed after installing or cancelling.

The browser route stays as a fallback (“Browser”), with a note that a trailing `.zip` just needs deleting.

This adds one Android permission (`REQUEST_INSTALL_PACKAGES`), used only to hand a verified installer to the system. It does not go online and reads no files. The permission notes in the manifest were updated to say so.

## 2. Fixed: the default update source kept landing on GitHub (Windows + Android)

**Symptom**: GitHub was never selected by hand and Gitee is the default, yet the update check at launch read from GitHub — and after closing that window it showed Gitee again.

**Two causes, both in the decision logic**:

- The “should this be Gitee?” check treated the **interface language** as “where the user is”. An English interface was read as “abroad” and sent the check to GitHub. The user had only changed the interface language.
- On Android the check re-read the process-default locale on every call. Right at launch, before the system configuration is applied, that value can still be English and only becomes Chinese after the UI renders — so the same “auto” decision was GitHub at that instant and Gitee a moment later. That is exactly the “GitHub on launch, Gitee after closing the window” behaviour.

**Fix**:

- The decision looks only at the system, **the interface language no longer takes part**;
- It is computed once at launch and cached, so it cannot flip mid-session;
- The rule: Chinese system → Gitee; non-Chinese but UTC+8 (mainland China, Hong Kong/Macao/Taiwan of China, Singapore, etc.) → still Gitee; GitHub only when the language is non-Chinese **and** the time zone is not UTC+8; if either cannot be determined, Gitee is the fallback;
- Per-channel timeout went from 8s to 10s (Android 10s connect / 12s read): a slow first packet on mobile data used to be judged as dead and silently fell through to the next channel;
- When a fallback does happen, the UI now says “Gitee could not be reached, so GitHub was used” instead of leaving the user to guess.

`dev/test_source_pick.py` pins these rules (including “an English interface must not push Chinese users to GitHub”) and runs as step 14 of the main self-check.

## 3. New: the back button / edge swipe asks before leaving (Android)

**Symptom**: file loaded, boxes drawn, one swipe from the screen edge — the app closed and the unsaved work was gone, with no chance to save.

**Fix**: while a file is open, both the back button and the full-screen gestures are caught, and a small dialog offers three ways out:

- **Keep editing** (primary, the safe default);
- **Save, then leave** — only shown once a masked result exists; it saves first, then returns;
- **Leave anyway** — returns to the app's home screen (not a process kill), where another file can be picked.

Back no longer means “exit”: the first back goes to the home screen, and back from there exits.

## 4. Improved: Windows warns before the tab is closed (Windows)

The Windows build is a local page in your default browser, with no native window to intercept, so it uses the only mechanism browsers allow: while a file is open, closing or reloading the tab raises the browser's “leave this page?” prompt. The wording is the browser's and cannot be customised, but it does prevent a stray close from discarding your selection.

The Windows update dialog also now says which source the result came from, and when a fallback happened.

## 5. Engineering: a regression suite for the default update source

- New `dev/test_source_pick.py`: six groups — Chinese system, non-Chinese in UTC+8, clearly abroad, undeterminable environment, interface-language interference, explicit choice wins;
- Wired into `dev/selfcheck.py` as step 14, alongside the release-body and annotation/bookmark suites;
- `UPDATE_TIMEOUT` is documented, so nobody "optimises" it back to 8s.

## 6. Known limitations (unchanged)

- Android output is still full-page images (JPEG re-render, then assembled): the masked PDF is not searchable, its text cannot be copied, and it is usually larger. The Windows build keeps the vector layout and removes only the text layer at the hits.
- Annotations are covered whole: if one annotation mixes sensitive content with text worth keeping, the whole annotation goes.

## 7. Downloads

- Windows: `PDFPrivacyMasker-1.4.5.exe` (portable, no install)
- Android: `PDFPrivacyMasker-1.4.5-arm64.apk` (arm64-v8a, Android 8.0+)
- Checksums: `SHA256SUMS.txt`

Install straight over the previous version. **When upgrading from v1.4.3 / v1.4.4 on Android**, a trailing `.zip` on the downloaded file means the old build still used the browser — delete the `.zip` and it installs. After this build it no longer happens.

---

# v1.4.4 版本说明（Windows + 安卓）

**中文** | [English](#v144-release-notes-windows--android)

更新级别：建议

> **一句话**：注释和书签里只出现的姓名地址不再漏打；安卓注释文字改成整块马赛克；4 位一组的银行卡认得出；座机号在列表里也遮住了；更新弹窗先给一句话摘要，再按 Windows / 安卓分开列详细。

这一版补掉上一版留下的三处同类残口：注释和书签里**只出现**姓名或地址时不再漏打；安卓端注释里的文字会被渲染成像素、原来永远打不到，现在按注释矩形整块盖马赛克；顺带把「4 位一组」印法的银行卡号纳入识别，并修正座机号在列表里没有遮挡的问题。校验和文件这次也一起挂到发布页了。

---

## 1. 修复：注释和书签里独自出现的姓名、地址会漏（Windows）

上一版清洗注释和书签时，只把「正文已经命中的值」当匹配表。问题是注释和书签是独立对象——正文里压根没出现过的姓名、地址，根本不会进这张表，于是原样留着：

```
书签: 附件：某姓名 体检报告                ← 没打
注释: 复核：某姓名 某住址   ← 整条保留
```

现在把注释的正文 / 主题 / 标题、以及书签标题本身，直接喂给行内识别器（`_scan_line`）跑一遍，号码、姓名、地址、出生日期都能就地认出来，不再依赖正文命中：

```
书签: 附件：赵** 体检报告
注释: 整条删除（注释的弹出内容、作者名都可能带残留，改一半容易漏）
```

姓氏仍然保留，干净的书签和注释不动。

## 2. 修复：安卓端注释里的文字会变成像素，永远打不到（安卓）

安卓打码是「整页渲染成位图 → 在命中处做马赛克 → 重组成新 PDF」。注释对象确实不会跟着进新文件，但 **PdfRenderer 渲染整页时会把注释一起画进位图**：FreeText（自由文本）和高亮附言里的号码，就在渲染那一刻变成了像素，正文文字识别永远看不到它们。

所以上一版发布说明里那句「安卓整页重绘、注释不会带过去，无需改动」不准确，这里更正：普通便签通常只剩一个小图标，风险低；FreeText 是实打实会漏的。

修法是打码时先用 PDFBox 读出每页注释的内容、主题和标题，命中敏感内容就把该注释的矩形整块做像素马赛克（页面带 `/Rotate` 时按顺时针角度换算到渲染方向），结果里统计为「注释」。宁可整块盖掉，也不去猜注释内部的字形位置——注释的排版由阅读器决定。

## 3. 新增：认得出「4 位一组」印法的银行卡号（Windows + 安卓）

真实卡面和银行回单几乎都是 `某银行卡号` 这种 4 位一组的写法，原来只认连续 16~19 位数字，整串被漏掉。现在两种写法都认，去掉分隔符后仍然要过 Luhn 和「至少 5 种不同数字」两道校验，所以订单号之类的不会被误判（实测「订单号 2026 1112 3344 5566」不打码）。另外标签兜底里补上了「银行卡 / 储蓄卡 / 信用卡」这几种写法。

## 4. 修复：座机号在列表里没有被遮住（Windows + 安卓）

掩码函数里没有座机号分支，`某座机号` 会原样显示在结果列表和注释打码里。现在与手机号一致：`0512****1234`。

## 5. 工程：注释 / 书签回归并进主自检

- `dev/test_scrub_notes.py` 增加了「正文里没有、只在注释或书签里出现」的姓名和地址用例，正好是这次修的那一类；
- `dev/selfcheck.py` 主流程新增第 12 项，自动跑上面那套注释/书签用例——以前只靠单独执行，改别的地方时容易忘。

## 6. 改进：更新弹窗先给一句话，再按平台列详细（Windows + 安卓）

检查更新的弹窗（启动时自动检查、设置里手动检查，两个都一样）现在分成三层：

1. **一行摘要**：取自发布页正文里那句「一句话」，控制在 100 字内，只说最要紧的几条；
2. **详细条目**：按 Windows / 安卓 分开标注，可以上下翻看，不用跳出去；
3. **末尾一条「具体详见 Release 页面」**：想看全文点这里。

摘要是从仓库的发布页正文里读的，不是写死在程序里——以后发版只要正文里带上那行「一句话」，弹窗自动就跟着变；正文没写也不会报错，弹窗就和以前一样。

## 7. 已知限制（补充说明）

- **安卓端的输出是图片**：整页重绘为 JPEG 再组装，所以打码后的 PDF 不能搜索、不能复制文字，体积通常也比原文件大；Windows 版保留矢量版面、只抹掉命中处的文字层。这是为了「彻底抹除文字层」有意做的取舍，之前的发版说明没有写清楚，这次补上。
- 注释是整块盖掉的：如果一条注释里既有敏感内容、又有需要保留的说明，那整条都会没。想保留就单独再写一条干净注释。

## 8. 下载

- Windows：`PDFPrivacyMasker-1.4.4.exe`（免安装，双击即用）
- 安卓：`PDFPrivacyMasker-1.4.4-arm64.apk`（arm64-v8a，Android 8.0+）
- 校验和：`SHA256SUMS.txt`（这次随发布一起上传）

升级不用卸载旧版，直接覆盖安装即可。

---

# v1.4.4 Release Notes (Windows + Android)

[中文](#v144-版本说明windows--安卓) | **English**

Update level: suggested

> **In one line**: Annotation and bookmark leaks fixed; Android comment text now mosaicked; grouped bank cards and landlines covered; the update dialog now leads with a one-line summary and splits the details by platform.

This release closes the three related gaps left by the previous one: names and addresses that appear **only** inside annotations or bookmarks are no longer missed; on Android, text inside annotations was being rendered into pixels and could never be masked, so those annotation boxes are now mosaicked whole; on top of that, bank cards printed in groups of four are now detected, and landline numbers are masked in the result list. The checksum file is attached to the release this time as well.

## 1. Fixed: names and addresses that only appear in annotations or bookmarks (Windows)

The previous release scrubbed annotations and bookmarks by reusing only the values already found in the body text. Annotations and bookmarks are separate objects, so a name or address that never appeared in the body was not in that list and stayed untouched:

```
bookmark: 附件：某姓名 体检报告                <- not masked
annotation: 复核：某姓名 某住址   <- kept as is
```

The scrubber now feeds the annotation's contents / subject / title and the bookmark title through the same line scanner used for the body (`_scan_line`), so numbers, names, addresses and birth dates are recognised in place, with no dependency on the body:

```
bookmark: 附件：赵** 体检报告
annotation: deleted entirely (popup contents and author name can carry leftovers; a partial rewrite is easy to get wrong)
```

Surnames are still preserved, and clean bookmarks/annotations are left alone.

## 2. Fixed: text inside annotations became pixels on Android and was never masked (Android)

Android redaction renders each page to a bitmap, mosaics the hits, then assembles a new PDF. The annotation objects themselves do not carry over — but **PdfRenderer draws annotations into that bitmap**. A phone number inside a FreeText annotation or a highlight note becomes pixels at render time, so text detection can never see it.

That makes the previous release note ("Android re-renders the page, annotations never make it into the output — nothing to fix there") inaccurate. Correcting it: a plain sticky note usually leaves only a small icon, which is low risk; FreeText genuinely leaks.

The fix reads each page's annotation contents, subject and title with PDFBox before masking, and mosaics the annotation's whole rectangle when it contains sensitive content (converted for `/Rotate` when present); the tally shows up as "Comment". Covering the whole box beats guessing where the glyphs sit inside an annotation — its layout is up to the reader.

## 3. New: bank cards printed in groups of four (Windows + Android)

Real cards and bank receipts almost always read `某银行卡号`; only contiguous 16–19 digit runs were detected before, so the whole number was missed. Both forms are accepted now, and the digits still have to pass Luhn plus the "at least 5 distinct digits" check, so order numbers are not flagged (measured: `订单号 2026 1112 3344 5566` stays untouched). The label fallback also accepts 银行卡 / 储蓄卡 / 信用卡.

## 4. Fixed: landline numbers were not masked in the result list (Windows + Android)

The masking helper had no landline branch, so `某座机号` was displayed verbatim in the result list and in annotation scrubbing. It now matches the mobile rule: `0512****1234`.

## 5. Engineering: annotation/bookmark regression joined the main self-check

- `dev/test_scrub_notes.py` gained cases for names and addresses that appear only inside annotations or bookmarks — exactly the gap fixed here;
- `dev/selfcheck.py` gained step 12, which runs that suite automatically. Previously it was a separate script and easy to forget.

## 6. Improved: the update dialog leads with one line, then lists details per platform (Windows + Android)

The update dialog (both the automatic check at launch and the manual one under Settings) now has three layers:/n/n1. **A one-line summary** — taken from the “In one line” line in the release body, kept under 100 characters, only the changes that matter most;
2. **Detailed items** — tagged Windows / Android, scrollable in place, no need to leave the app;
3. **“Full notes on the release page”** at the bottom — click through for everything.

The summary is read from the release page body at runtime, not hard-coded: keep that line in the release notes and the dialog follows automatically. If a release omits it, nothing breaks — the dialog looks like it used to.

## 7. Known limitations (added)

- **Android output is images**: pages are re-rendered as JPEG and assembled, so the redacted PDF is not searchable, its text cannot be copied, and the file is usually larger. The Windows build keeps the vector layout and only removes the text layer at the hits. This is a deliberate trade for wiping the text layer, and earlier release notes never spelled it out — now they do.
- Annotations are covered as a whole: if one annotation holds both sensitive content and text worth keeping, the entire annotation goes. Write a separate clean note in that case.

## 8. Downloads

- Windows: `PDFPrivacyMasker-1.4.4.exe` (portable, no install)
- Android: `PDFPrivacyMasker-1.4.4-arm64.apk` (arm64-v8a, Android 8.0+)
- Checksums: `SHA256SUMS.txt` (uploaded with the release this time)

You can install straight over the previous version.

# v1.4.3 版本说明（Windows + 安卓）

更新级别：建议

**一句话结论**：这一版对着豆包 AI 在云端 Linux 沙箱里实测出的问题清单逐条核实——真实存在的全部修掉，判断有误的也写明理由。更新器不再放宽证书校验、只认官方下载域名；检查方式（自动/手动）和更新源（Gitee/GitHub）都能自己选，默认按环境走 Gitee；打码时连 PDF 注释和书签标题也一起清洗；跨年后身份证不会因为年份上限写死而漏打。工程上拆了 4000 行的单文件，并加了跨端一致性测试。

---

## 1. 安全：更新器不再接受不可信的下载地址

- **删掉了放宽证书校验的兜底分支。** 旧版在直连失败时会用 `ssl.CERT_NONE` 再试一次，等于放弃证书验证——链路上只要有人做中间人，返回的 JSON 就能把「下载地址」换成任意站点。现在只有严格校验一条路，失败就如实报错（提示里会显示是哪个通道、什么原因）。
- **新增下载域名白名单。** GitHub 的发布资产只认 `github.com` / `objects.githubusercontent.com` / `release-assets.githubusercontent.com` / `codeload.github.com`，Gitee 只认 `gitee.com`（含子域）。白名单外的地址一律不使用，只给发布页链接。安卓端同样加了一份白名单。

## 2. 新增：更新方式和更新源都能自己选（Windows + 安卓）

设置里多了两个选项，两端界面一致：

- **检查方式**：「自动检查（启动时）」/「手动检查」。选自动，每次启动在后台静默查一次，没网就跳过；选手动，只有点「检查更新」才联网，平时一个请求都不发。
- **更新源**：「Gitee（建议中国大陆用户）」/「GitHub」。默认值按环境判断：

| 环境 | 默认源 |
| --- | --- |
| 简体中文系统 + 中文界面 | Gitee |
| 明确是其他语言 | GitHub |
| 语言取不到、判断失败 | Gitee（兜底） |

判断依据是系统界面语言（Windows 读 `GetUserDefaultUILanguage`，安卓读 `Locale`）加软件内语言设置。选中的源连不上时会自动换另一个再试，不会因为选错源就查不了更新；系统代理是坏配置（指向已失效的端口）时，每个通道还会再直连试一次——这一步只换连接方式，证书校验始终严格。窗口标题里会标出这次结果来自哪个通道。

## 3. 隐私：注释与书签也一起清洗（Windows）

正文打码用的是「抹除文本层 + 贴马赛克」，碰不到 PDF 的注释（批注、便签、高亮附言）和书签标题——这两类是独立对象，内容会原样留在成品里，和 README 里「文字层一并抹除」的说法确实矛盾。现在 `redact()` 末尾会再洗一遍：

- **注释**：内容 / 标题 / 主题里出现手机号、身份证、银行卡、邮箱、座机，或本次正文已命中的姓名、地址 → 整条删除（改一半容易漏，尤其是回复串）。
- **书签**：标题按同一套规则打码（`第一章 联系人 13812346780` → `第一章 联系人 138****6780`），层级和目标页保持不变，条数不变。
- 干净的注释和书签不受影响。

安卓端本来就是按页重绘成图片再组装新 PDF，注释和书签天然不会带过去，无需改动。

## 4. 修复：跨年后身份证会漏打

身份证合理性校验里把出生年份上限写死成了 `2026`（Python 和 Kotlin 各一处）。跨年之后，当年出生的号码会被判成「不合法」而漏打。现在改成跟随系统时钟取当前年份。

## 5. 工程改动

- **声明里补上 Gitee 镜像地址**：关于窗口、首页页脚、`--about` 输出、`NOTICE.md` 和附加条款里出现的 GitHub 地址，都并列了 `gitee.com/bio234/pdf-privacy-masker`。国内打不开 GitHub 时，使用者和二次开发者仍然能追溯到出处。
- **拆分了单文件**：`pdfmask.py` 从 4077 行降到 2644 行。首页那一整页 HTML/CSS/JS 移到 `pdfmask_webui.py`，检查更新移到 `pdfmask_update.py`。打包仍是单文件 exe，行为不变。
- **新增跨端一致性测试**：`test/rules_golden.json` 存的是 Python 端在同一份样张上的识别结果，安卓单元测试 `RuleParityTest` 用 PDFBox 读同一份 PDF、跑 Kotlin 的 `Detector`，逐条比对 `page/type/text`。任何一端改了规则没同步，测试立刻失败。
- **测试产物不再污染工作区**：`selfcheck.py` 及其调用的生成脚本统一写到临时目录（可用 `PDFMASK_TEST_DIR` 指定），跑完 `git status` 是干净的。
- **Kotlin 正则提前编译**：`Detector` 里循环内反复 `Regex(...)` 的两处改为对象级常量。
- **马赛克种子**：`hash((page, y))` 实测跨进程稳定（整数/浮点的 hash 不受 `PYTHONHASHSEED` 影响），没有改动；已加注释说明，避免以后被误判成随机种子。

## 6. 下载

- Windows：`PDFPrivacyMasker-1.4.3.exe`（免安装，双击即用）
- 安卓：`PDFPrivacyMasker-1.4.3-arm64.apk`（arm64-v8a，Android 8.0+）

安装包 SHA256 见 `SHA256SUMS.txt`。升级不用卸载旧版，直接覆盖安装即可。

---

# v1.4.3 Release Notes (Windows + Android)

Update level: suggested

**TL;DR** — this release works through the list of issues Doubao AI reported after testing the app in a cloud Linux sandbox: every real issue is fixed, and the few that were not are explained below. The updater no longer relaxes TLS verification and only accepts download links from the official release hosts; both the checking mode (automatic / manual) and the update source (Gitee / GitHub) are now user-selectable, defaulting to Gitee by environment; redaction also scrubs PDF annotations and bookmark titles; the hard-coded year cap that leaked ID numbers after New Year is gone. On the engineering side, the 4,000-line single file was split up and a cross-platform parity test was added.

## 1. Security: the updater refuses untrusted download URLs

- **Removed the `ssl.CERT_NONE` fallback.** The old code retried with certificate verification disabled, which is exactly what a man-in-the-middle needs to swap the "download URL" in the JSON response. Only strict verification is used now; on failure it reports the channel and the reason.
- **Download host allowlist.** GitHub assets are only accepted from `github.com`, `objects.githubusercontent.com`, `release-assets.githubusercontent.com` and `codeload.github.com`; Gitee only from `gitee.com` (and subdomains). Anything else falls back to the release page. Same rule on Android.

## 2. New: pick how and where updates are checked (Windows + Android)

Two new settings, identical on both platforms:

- **Checking mode**: "Automatic (at launch)" / "Manual only". Automatic runs one silent check at startup and skips it when offline; manual sends nothing at all until you press "Check for updates".
- **Update source**: "Gitee (recommended in mainland China)" / "GitHub". The default follows the environment:

| Environment | Default source |
| --- | --- |
| Simplified Chinese system + Chinese UI | Gitee |
| Clearly another language | GitHub |
| Language unavailable / detection failed | Gitee (fallback) |

The decision uses the system UI language (Windows: `GetUserDefaultUILanguage`; Android: `Locale`) plus the in-app language setting. If the chosen source cannot be reached, the other one is tried automatically, so picking the "wrong" source never blocks updates. When the system proxy is a stale broken config, each channel also gets one direct-connect retry — that only changes the route, certificate verification stays strict. The result card shows which channel answered.

## 3. Privacy: annotations and bookmarks are scrubbed too (Windows)

Redaction only covered page text; annotations (comments, sticky notes, highlight notes) and bookmark titles are separate objects and used to survive untouched, contradicting the README's "text layer erased as well". `redact()` now also:

- **Deletes annotations** whose content / title / subject contains a phone number, ID number, bank card, email, landline, or a name/address already matched in the text.
- **Masks bookmark titles** with the same rules (`Contact 13812346780` → `Contact 138****6780`), keeping level, target page and count unchanged.
- Leaves clean annotations and bookmarks alone.

Android renders each page to a bitmap and assembles a new PDF, so annotations and bookmarks never make it into the output — nothing to fix there.

## 4. Fixed: ID numbers leaking after New Year

The plausibility check capped birth year at `2026` (one place in Python, one in Kotlin), so IDs of people born in the new year were rejected and therefore not masked. It now follows the system clock.

## 5. Engineering

- **Gitee mirror added to every attribution spot**: the About window, footer, `--about` output, `NOTICE.md` and the additional terms now list `gitee.com/bio234/pdf-privacy-masker` next to the GitHub URL, so users and downstream developers can still trace the origin when GitHub is unreachable.
- **Single file split**: `pdfmask.py` went from 4,077 to 2,644 lines; the web UI moved to `pdfmask_webui.py`, the update logic to `pdfmask_update.py`. The packaged app is still a single exe.
- **Cross-platform parity test**: `test/rules_golden.json` holds the Python results on a fixed sample; the Android `RuleParityTest` reads the same PDF with PDFBox, runs the Kotlin `Detector` and compares `page/type/text` item by item.
- **Test output no longer pollutes the work tree**: `selfcheck.py` writes to a temp directory (`PDFMASK_TEST_DIR` to override).
- **Kotlin regexes hoisted** out of loops in `Detector`.
- **Mosaic seed**: `hash((page, y))` is in fact stable across processes (int/float hashing is not affected by `PYTHONHASHSEED`), so it was left as is with a comment.

## 6. Downloads

- Windows: `PDFPrivacyMasker-1.4.3.exe` (portable, no install)
- Android: `PDFPrivacyMasker-1.4.3-arm64.apk` (arm64-v8a, Android 8.0+)

SHA256 sums in `SHA256SUMS.txt`. You can install straight over the previous version.

---

# v1.4.2 版本说明（Windows + 安卓）

> 最新一版在最上面。要发版就照这一节写 Release 正文，历史版本原样往下翻。
> 文档地图看 [DOCS.md](DOCS.md)，发版步骤看 [docs/06](docs/06-发布Release操作指南.md)。

**一句话结论**：这一版把「检查更新」从手动变成自动——打开程序就查一次，有新版本直接用默认浏览器打开下载页；网络不通就静默跳过，绝不影响你打码；更新窗口全程都能关，关之前最多劝你一句（建议 / 强烈建议两档，都不拦路）。顺便在赞赏码那一页加了「给仓库点个 Star」，不想花钱也有表达支持的方式。

---

## 1. 新增：打开即自动检查更新（双端）

| | 安卓 | Windows |
| --- | --- | --- |
| 触发时机 | 每次冷启动 `AppRoot` 时 | 每次打开主窗口、页面脚本加载完时 |
| 用的是哪套逻辑 | 与「设置 → 检查更新」同一个 `Updater.check()` | 与手动检查同一个 `/api/check_update` |
| 发现新版本 | 自动 `ACTION_VIEW` 调用系统默认浏览器打开发布页 | 自动 `webbrowser` 打开默认浏览器 |
| 备选路径 | 窗口里同时给「用浏览器下载」「复制链接」 | 窗口里同时给「用浏览器下载」「复制链接」 |
| 已是最新 | 什么都不显示 | 什么都不显示 |
| 断网 / 超时 / 没有适用安装包 | 静默跳过，直接进主程序 | 静默跳过，直接进主程序 |
| 网络慢 | 1.2 秒还没结果才弹提示，右上角可关 | 同左 |

手动检查没有删除，位置还是「设置 → 版本与更新 → 检查更新」，两种方式共用同一套版本解析。

## 2. 新增：卡住能跑，全程可关

自动检查最怕的是「网络半通不通、转圈转到天荒地老」。这一版给了三道保险：

1. **单次请求 8 秒超时**：`connectTimeout` / `readTimeout` 都是 8 秒（Windows 是 `UPDATE_TIMEOUT = 8`）。
2. **总预算 12 秒**：超过就当作卡住，直接给「进入主程序」；安卓端另有一个「跳过，先进入」。
3. **任何时候都有出口**：检查中窗口右上角有 ×；超时窗口有「进入主程序」；发现新版本的窗口有「暂不更新」，点了也一定能关掉。

没有「不更新就不给用」这一档，原因很简单：工具的优先级永远是「先把活干完」。提醒方式见第 3 节。

## 3. 新增：建议更新 / 强烈建议更新两档（双端，都能关）

更新级别由**发布正文**决定，客户端只认一个标记：

| 正文里写 | 客户端表现 |
| --- | --- |
| `更新级别：强烈建议` | 橙红徽标 + 「强烈建议更新到 vX」；点「暂不更新」先弹一次挽留话术 |
| `更新级别：建议` | 蓝色徽标 + 「发现新版本 vX」；点「暂不更新」同样先挽留一次，语气更轻 |
| 什么都没写 | 按**建议**处理 |

**两档都能关**：窗口右上角一直有 ×，挽留只有一次——第一次点「暂不更新 / 以后再说 / ×」给一段挽留话术，再点「我还是要用旧版（先这样，下次再说）」就真的放行，不会再拦。

早期版本用过的隐藏注释 `<!-- update:force -->` 仍然认，但只降级成「强烈建议」，不再锁人——历史 Release 正文不用改也不会突然卡住谁。

**刻意不做的判断**：正文里单独出现「强烈建议」几个字**不算**标记。正文里难免会写「强烈建议先备份原文件」这种句子，用它当关键词会误判，所以只认行首的完整标记。

## 4. 新增：赞赏页加「给仓库点 Star」+ 国内赞赏入口（双端）

| 位置 | 加了什么 |
| --- | --- |
| 安卓「关于与开源信息」 | 「星标仓库 = 最好的支持」卡片 + 「去点 Star」按钮；下面才是「国内用户：微信扫码，请我喝杯奶茶」与赞赏码；赞赏码下方新增「保存赞赏码」按钮（长按依然有效） |
| Windows「关于」 | 同样的 Star 卡片与按钮；赞赏码上方加了「国内用户：微信扫码，请我喝杯奶茶（金额随意）」一行 |

「去点 Star」直接打开发布仓库首页，打不开浏览器时自动把地址复制到剪贴板并提示。

## 5. 版本号

| 项目 | 上一版 | 本版 | 安装包 |
| --- | --- | --- | --- |
| Windows | 1.4.1 | **1.4.2** | `PDFPrivacyMasker-1.4.2.exe` |
| 安卓 | 1.4.1 | **1.4.2**（versionCode 9） | `PDFPrivacyMasker-1.4.2-arm64.apk` |

两端继续共用同一个版本号 —— 自动检查会读「本平台最新包」，两端同时发才不会出现「提示有新版本、点开只能下到另一种格式」的尴尬。

## 6. 验证情况

- 安卓：`testDebugUnitTest` / `testReleaseUnitTest` 全量通过，含更新级别标记解析 3 例（识别、不误判、跟随最新版本）。
- Windows：`python dev/make_ui_preview.py` + Edge 无头渲染，核对「建议更新 / 强烈建议更新 / 检查中卡住 / 两档挽留」五个状态的中文界面；`node --check` 校验内嵌前端 JS；`dev/smoke_exe.py` 跑通打包后的 exe。
- **如实说明**：自动检查的真实联网行为没法在这台机器上完整复现（GitHub 访问受限），验证的是「解析 + 分支 + 界面」这三段；真机上第一次启动的表现请你亲自看一次。

## 7. 发版时怎么标级别

在 Release 正文**最上面**加一行：

- 建议更新：`更新级别：建议`
- 强烈建议更新：写成 `更新级别：强烈建议`

两档都能关，强烈建议只是提醒更醒目、关之前多劝一句。正文里没有这一行时一律按建议处理。这一行同时给两个平台读，不用分开写。

## 8. 顺手修掉：Windows 端手动检查其实一直是 404

做自动检查时发现的：前端调 `/api/check_update` 用的是 GET，可这个接口当初只注册在 POST 分支里，所以 Windows 端点「检查更新」拿到的永远是 `HTTP 404`，界面上表现为「检查失败 · 请求失败 (404)」——很容易被当成网络问题。

这一版给同一个地址补上了 GET 分支（POST 仍然保留），手动和自动走的是同一条路。**这是这一版唯一一个「修老问题」性质的改动**，其余都是新增。

## 9. 升级须知

- 安卓可覆盖安装（同签名、versionCode 递增）。
- Windows 换 exe 即可，配置文件与保存位置设置都保留。
- 自动检查只读一个公开版本号，不上传文件；断网时它连提示都不会有，不影响离线使用。

---

# v1.4.1 版本说明（Windows + 安卓）

> 最新一版在最上面。要发版就照这一节写 Release 正文，历史版本原样往下翻。
> 文档地图看 [DOCS.md](DOCS.md)，发版步骤看 [docs/06](docs/06-发布Release操作指南.md)。

**一句话结论**：上一版关于页写着「长按图片可保存」，实际上那张赞赏码压根没接长按手势，按下去毫无反应。这一版把保存真正做出来了——安卓长按存进相册，Windows 加了一个看得见的「保存赞赏码」按钮。

---

## 1. 修复：赞赏码长按无反应（安卓）

| | 说明 |
| --- | --- |
| 现象 | 关于页文案写「微信扫码 · 金额随意 · 长按图片可保存」，但长按没有任何反馈，也存不下来。 |
| 原因 | 那张图就是一个纯静态 `Image`，`Modifier` 上从来没挂过长按手势。文案是 1.4.0 写死的，功能没跟上。 |
| 现在 | 长按立刻有触觉反馈，并把二维码存进相册 `Pictures/PDFPrivacyMasker/PDFPrivacyMasker-赞赏码.png`，底部弹一条「已保存到相册：…」提示。 |
| Android 8 / 9 | 这两版往相册写需要存储权限，而本项目坚持不申请存储权限，所以改为弹出系统「保存到…」选择器，由你当场决定存哪里——同样零权限。 |
| 失败怎么办 | 不会静默失败：弹「保存失败，可以截屏后用微信提取文字」。 |
| 连点会不会存一堆 | 不会。保存过程中重复长按会被忽略，存完才恢复。 |

顺带确认：这次没有新增任何权限，`AndroidManifest.xml` 里仍然只有一条 `INTERNET`（只用于手动检查更新）。

## 2. 改进：Windows 关于窗的赞赏码

原来只有一行小字「右键可保存图片」——确实能用，但绝大多数人不会想到去右键。现在二维码下面多了一个**「保存赞赏码」**按钮，点一下直接下载成 `PDFPrivacyMasker-赞赏码.png`，说明文字也改成「微信扫码 · 金额随意 · 点下面的按钮保存图片」。

英文界面下按钮是「Save the tip QR」，说明文字同步为英文，下载文件名变成 `PDFPrivacyMasker-thanks-qr.png`。

## 3. 版本号

| 项目 | 上一版 | 本版 | 安装包 |
| --- | --- | --- | --- |
| Windows | 1.4.0 | **1.4.1** | `PDFPrivacyMasker-1.4.1.exe`（34.08 MB） |
| 安卓 | 1.4.0 | **1.4.1**（versionCode 8） | `PDFPrivacyMasker-1.4.1-arm64.apk`（14.14 MB） |

两端继续共用同一个版本号。**Windows 这一版功能上只有第 2 节那一处改动**，其余与 1.4.0 完全一致；之所以也发一个包，是为了让两端版本号对齐、免得 Windows 用户点「检查更新」时看到「有新版本 1.4.1」却只能下到 apk。

## 4. 验证情况

- 安卓：新增 2 条长按回归测试（长按触发保存、单击不触发），Robolectric 真实控件点击；`testDebugUnitTest` 44 例全通过，`testReleaseUnitTest` 42 例全通过。
- Windows：用 `dev/make_ui_preview.py` + Edge 无头渲染核对中英文关于窗，按钮位置、文案、下载文件名均正确。
- **如实说明**：手上没有安卓真机，相册实际落盘只在测试环境与代码路径上验证过，没做真机验收。装到手机上点一次长按，能弹出「已保存到相册」即算通过。

## 5. 升级须知

- 安卓可直接覆盖安装，数据不受影响（同一签名、versionCode 递增）。
- Windows 换 exe 即可，配置文件与保存位置设置都留着。
- 提醒一句：Release 附件必须叫 `PDFPrivacyMasker-1.4.1.exe` / `PDFPrivacyMasker-1.4.1-arm64.apk`，检查更新就是从文件名里读版本号的。

---

# 版本升级说明 · v1.4.0（Windows + 安卓）

> 这是**唯一一份**版本升级说明。以前 Windows 和安卓各写一份、内容还互相打脸的情况，从这一版起不再有。
> 想找别的文档，看 [DOCS.md](DOCS.md)；想直接上手用，看 [README.md](README.md)。

**一句话结论**：这一版把 Windows 端和安卓端拉到同一个版本号 1.4.0，两端都能在设置里手动检查更新、都能中英文切换、都能双击方框取消/恢复打码；安卓端补上了拖框放大镜，并且把手指挡字和"预览时勾选项跑没"这两个老问题一次解决。

---

## 0. 版本对照

| 项目 | 上一公开版本 | 本版 | 安装包 | 体积 | 适配 |
| --- | --- | --- | --- | --- | --- |
| Windows | v1.3.0 | **v1.4.0** | `PDFPrivacyMasker-1.4.0.exe` | 35.73 MB | Windows 10 / 11，64 位，免安装单文件 |
| 安卓 | 无（首次公开） | **v1.4.0** | `PDFPrivacyMasker-1.4.0-arm64.apk` | 14.83 MB | Android 8.0+（minSdk 26），arm64-v8a |

安卓端 1.0.0 ~ 1.2.3 都是内部迭代，从未公开；本次直接以 1.4.0 与 Windows 端对齐发布。

---

## 1. 双端同步新增

### 1.1 双击取消 / 恢复单处打码

| | 说明 |
| --- | --- |
| 怎么操作 | **安卓**：手指双击预览页上的任意一个方框。**Windows**：鼠标双击页面上的任意一个方框。 |
| 管哪些框 | 自动识别出来的红框、手动拖出来的蓝虚线框，一视同仁。 |
| 效果 | 双击 → 该处打码取消，框变灰；再双击 → 恢复打码。 |
| 点得中吗 | 命中判定在框外各留了一点余量（安卓 10dp、Windows 6px），小字框也能点中；框重叠时取最上面那一层。 |
| 会提示吗 | 会。安卓弹底部短提示「已取消这处打码 / 已恢复这处打码」，Windows 弹同样的 toast，并带上这一处的文字内容。 |

以前要取消某一处，只能去列表里找到那一行再取消勾选；小字、密集表格里根本找不到。现在直接在页面上点。

### 1.2 顶部功能提示条

两端都在处理页顶部加了一条不占地方的浅底提示，写明这两个新操作：

- 安卓：`拖动可框选 · 双击方框取消或恢复打码`
- Windows：`拖动框选 · 双击方框取消/恢复打码`

Windows 窗口宽度小于 1040px 时这条会**自动隐藏**，避免和工具栏挤在一起；鼠标悬停原位置仍有完整说明。安卓在平板双栏布局下横跨顶部，不会挤压预览。

### 1.3 设置里手动「检查更新」

| | 说明 |
| --- | --- |
| 入口 | **安卓**：设置 → 版本与更新 → 检查更新。**Windows**：右上角「设置」→ 版本与更新 → 检查更新。 |
| 做什么 | 去 GitHub 读一次公开发布的版本号，和当前版本比大小。 |
| 有新版本 | 直接把默认浏览器打开到下载页，同时把链接明文显示出来。 |
| 已是最新 | 显示「已是最新版本」和当前版本号。 |
| 打不开浏览器 / 网络被拦 | 不装作没事：把链接明文摆出来，给一个「复制链接」按钮，再列出三步排查清单（安全软件或家长控制是否拦截浏览器、系统代理是否开着、防火墙是否拦截本程序联网）；最后还留了兜底——直接截屏这一屏，用微信「提取文字」把链接抠出来手动粘贴。 |
| 版本号从哪读 | 优先读安装包文件名里的版本（`PDFPrivacyMasker-1.4.0.exe` / `-1.4.0-arm64.apk`），读不到再退回 release 的 tag（`v1.4.0`）。 |
| 隐私 | 只发一个查版本号的请求，**不上传文件、不上传任何个人信息、不做任何埋点**。不点这个按钮就完全不联网。 |

### 1.4 中英双语即时切换

| | 说明 |
| --- | --- |
| 入口 | **安卓**：设置 → 界面语言。**Windows**：设置 → 界面语言 / Language。 |
| 切换方式 | 点一下立即整页切换，**不用重启**，选择会记住，下次打开还是这个语言。 |
| Windows 本版补齐了什么 | 以前只译了按钮和标题，正文段落、文件摘要、识别类型标签、状态栏仍是中文。本版把整段带行内标签的说明文字、随状态变化的文件摘要、状态栏提示、类型标签（手机号 / 身份证号 / 姓名…）全部纳入词表，切换时整页重算。 |
| 安卓本版补齐了什么 | 识别结果的分类标题、默认导出文件名（`文档.pdf` / `document.pdf`）、地址与生日的掩码格式（`（共 N 字）` / `-**-**`）都改为随语言走。 |

---

## 2. 安卓端本次新增（首次公开的功能全景）

安卓端此前没有公开版本，所以除了上面 4 项，下面这些也是这次一起交付的：

| 功能 | 说明 |
| --- | --- |
| 拖框放大镜 | 手指拖虚线框时，手指右上方浮出一个 96dp 的圆形放大镜（2.8 倍），实时放大手指底下的字。靠近屏幕边缘时自动翻到另一侧，不会被屏幕切掉。 |
| 镜内同步虚线框 | 镜子里不只有放大的字，**你正在拖的那条蓝色虚线框也一起放大画在镜内**，边框和手指位置始终对得上，不会出现"看到字但不知道框到哪"的情况。松手即消失。 |
| 预览与勾选同屏 | 预览区占满内容区（约 80% 屏高），识别结果做成底部折叠条 + 浮层面板：想看预览就收起，想勾选就点开，两者不再抢屏幕。 |
| 手动框选 | 在预览页按住拖出虚线框，松手即成为一个打码区域，与自动识别结果同一条打码路径，效果一样不可还原。 |
| 保存两问 | 首次导出时问你存到哪个文件夹，可勾「下次默认使用这个路径」「不再询问」；勾了不再询问且已授权目录，之后静默写入，重名自动加序号。 |
| 深色 / 浅色 / 跟随系统 | 三态可选，深色下红标、橙标另有一套配色（不是把浅色硬压暗）。 |
| 适配折叠屏与平板 | 宽屏走双栏，折叠屏按铰链宽度留白，空间太矮时自动收起预览区/翻页栏，不溢出。 |
| 全屏查看 | 点一下预览进全屏，全屏里同样能拖框、双击。 |

---

## 3. Windows 端本次新增

| 功能 | 说明 |
| --- | --- |
| 双击取消 / 恢复打码 | 见 1.1，鼠标双击即可，不用回列表找。 |
| 顶部提示条 | 见 1.2。 |
| 检查更新 | 见 1.3，走本地 `/api/check_update`，网络异常时会用放宽证书的方式重试一次再报错。 |
| 界面语言 | 见 1.4，设置面板里新增「界面语言 / Language」，与「版本与更新」并列。 |
| 版本号与文件属性 | 程序版本、`version_info.txt` 里的产品版本、关于页显示的版本统一为 1.4.0。 |

Windows 端原有的自动识别、手动框选、逐条确认、自定义保存位置、零改动原文件等能力没有变化，不重复列。

---

## 4. 本次修复的已知问题

| # | 端 | 现象（用户看到的） | 原因 | 现在 |
| --- | --- | --- | --- | --- |
| 1 | 安卓 | 手动拖了框，预览上什么都没有，看不出框住了哪 | 手动框只在导出时才参与打码，预览层没有画它 | 松手立刻出现蓝色虚线框，与自动框同一套绘制，翻页、切换语言后都在 |
| 2 | 安卓 | 看预览时，下面的识别结果和勾选项被挤出屏幕，"勾选没了" | 预览区与列表面板抢同一块高度，列表被压到视口外 | 预览固定占满内容区，列表改成底部折叠条 + 浮层面板，随时展开/收起，勾选状态不再被重置 |
| 3 | 安卓 | 放大镜里只有一个小圆点，看不到正在拖的虚线框 | 镜内只画了中心标记，没有把框坐标映射进去 | 框按同一倍率映射进镜内，镜里的边和手指位置一致 |
| 4 | 安卓 | 手指压在字上，看不出框边落在哪，只能凭感觉 | 没有放大，手指本身挡住了文字 | 手指右上方 2.8 倍放大镜，贴边自动翻转，松手消失 |
| 5 | 安卓 | 设置项变多后，面板底部按钮被切掉、点不到 | 面板高度写死 | 高度改为屏高的 88%，内容可滚动，任何机型都够按 |
| 6 | 安卓 | 英文界面下，分类标题、默认文件名、掩码格式还是中文 | 部分文案没走双语取值，直接写死 | 全部改为按语言取值 |
| 7 | 双端 | 英文界面里仍有零星中文残留 | 个别文案键尾部带全角空格，与词表键对不上 | 词表键统一去空白再匹配，命中率补齐 |
| 8 | Windows | 英文说明段落被截断、后半句消失 | 段落属性里用了单引号，英文 `don't` 的撇号把属性提前闭合 | 改用排版撇号 `don’t`，段落完整显示 |
| 9 | Windows | 切换语言后，文件摘要、状态栏、类型标签还停在旧语言 | 这些文字在渲染时算一次就不再更新 | 切换语言时整页重算，随语言变化的文字一起刷新 |
| 10 | 双端 | 检查更新在跳不过去时无路可走，只能干瞪眼 | 只尝试打开浏览器，没有别的出口 | 链接明文 + 复制按钮 + 三步排查清单 + 截屏 OCR 兜底 |

---

## 5. 升级前需要知道的几件事

1. **安卓端新增了一个网络权限**：`android.permission.INTERNET`。
   只在你主动点「设置 → 检查更新」时用一次；识别、打码、保存仍然全部在本机完成。
   安装时如果看到"网络"字样，不代表文件会被上传。
2. **安卓端仍然没有存储权限**：选文件走系统文件选择器，只拿到你挑中那一个文件的临时读权限；保存时由你当场决定写到哪里。
3. **版本号跳号是有意的**：为了两端共用同一个版本号，安卓从内部版本 1.2.3 直接跳到 1.4.0；Windows 公开版是 1.3.0（内部迭代到 1.3.4），本版统一为 1.4.0。功能上没有跳过任何东西。
4. **Windows 顶部提示条窄窗口会消失**：窗口宽度小于 1040px 时自动隐藏，这是为了不挤坏工具栏，不是坏了。
5. **旧设置会保留**：两端的语言、主题、保存位置偏好都存在本地，升级后沿用，不用重设。

---

## 6. 验证情况

已经做到的：

- 安卓 **42 例**单元测试与界面截图测试全部通过（含新增的 5 例检查更新解析测试、2 张更新结果卡片截图）。
- 识别内核回归：6 份测试文档共 **452 条**识别结果与 Windows 端**逐条 100% 一致**；纯净文档 **0 误报**。
- Windows 界面用 Edge headless 渲染导出 HTML 逐张核对：设置（中/英）、检查更新·有新版本、检查更新·失败、处理页英文、关于页英文。
- Windows 打包产物做过启动冒烟：进程存活，WebView 子进程正常拉起。

还没做到的（如实说明）：

- **安卓未做真机安装验收**。放大镜尺寸（96dp / 2.8 倍）、双击手感、不同机型的状态栏遮挡，只经过本地渲染核对，需要装到手机上实测。觉得放大镜太大/太小，可以在 `android/app/src/main/java/com/neurotracee/pdfmask/ui/WorkScreen.kt` 里改 `d` 与 `zoom` 两个参数。
- Windows 的浏览器跳转只在本机环境验证，未覆盖所有安全软件组合。

---

## 7. 发布附件命名（关系到检查更新能不能用）

「检查更新」是从**安装包文件名**里读版本号的。发布 Release 时附件必须按这个格式命名，否则只会退回读 tag，甚至提示「没有可用安装包」：

```
PDFPrivacyMasker-1.4.0.exe
PDFPrivacyMasker-1.4.0-arm64.apk
```

规则：`PDFPrivacyMasker-<版本号>` + 平台标识，安卓补 `-arm64`。中间不要加空格、不要写中文、不要省略版本号。
