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

---

## 2026-12-03 · 强化离线/轻量/低配置卖点（Bing 抓取前优化）
- 背景：Bing 已发现官网链接、尚未索引，用户要求在 48h 抓取窗口前强化“离线/轻量/低配置”，离线为核心特色。
- README（中英）：开头新增 `<h3>全程离线 · 不联网 · 不上传</h3>` + 双段强调（离线为核心、轻量不挑配置）；“能识别什么”末尾补一句全程离线；新增“三大特色”中英小节（表格：完全离线/轻量部署/低配置可跑，含适用场景与目标用户）。
- 官网（中英）：首屏加醒目离线强调块 `.offline-band`（大标题+说明+三标签：不联网·不上传/轻量免安装/低配置可跑），eyebrow 改“核心特色：全程离线”；why 区后新增 `#edge` 三卡区（离线卡带绿色“核心特色”标签与浅绿底突出）；steps/why 文案自然补离线。所有新文案进 I18N.zh/en 双词典，英文页重建。
- 准确性把控：轻量明确限定为“部署与使用方式——下载即用、不装环境”，未宣称安装包小（exe 73MB/AppImage 88MB）；离线说明唯一联网为可选更新检查、断网静默跳过。
- 新文件无需新增；改动文件：`README.md`、`site/index.html`、`site/en/index.html`、`site/assets/site.css`、`site/assets/site.js`（顺手清掉上轮 CSS 抽取残留的 `</style>`）。
- 验证：build_en --check / build_en_pages --check / seo --check 全过；1440 与 500 宽中英截图目视（首屏强调块、三大特色卡、手机单列均正常，无溢出/中文残留）；线上 / 与 /en/ 均 200（96.8/98KB，仍低于 Bing 125KB）；提交 `fc281d7` 的 pages/selfcheck/mirror-gitee 全 success，Gitee 同 SHA；IndexNow 6 条两端点 200；邮箱无失败通知。

---

---

## 2026-12-03 · 首页 CSS/JS 外链（Bing 125KB 警告）
- 背景：必应站长后台报首页 HTML 超过 125KB 软限制，建议把代码与样式移到单独文件。首页实测 157.6KB（样式 26.5KB + 主脚本 36.5KB + 下载脚本 3.2KB + 正文 86KB）。
- 做法：样式内联块 -> `site/assets/site.css`；两段脚本 -> `site/assets/site.js`（含 I18N 字典）与 `site/assets/dl.js`；HTML 改外链引用。正文与链接仍全部内嵌 HTML，结构化数据保持内联（爬虫要读）。
- `build_en.py` 的 `load_en_dict()` 改从 `assets/site.js` 读字典（原来从 index.html 读），英文件外链路径经 Translator 自动变 `../assets/`。详情页走独立 `en_texts.py`，不受影响。
- 效果：中文 / 与英文 /en/ 均从约 158KB 降到 92KB；线上实测 93.7KB / 94.6KB，三个外链资源全 200。
- 验证：`build_en --check`、`build_en_pages --check`、`seo --check` 全过；实渲染 DOM 确认语言按钮（EN/中文）、下载链接解析（dl.js 降级到 GitHub）都正常；1440 与 500 宽中英截图目视样式无丢失；提交 `1d4e827` 的 pages / selfcheck / mirror-gitee 三条流水线 success，Gitee 同步到同一 SHA；IndexNow 6 条 URL 两个端点均 200。
- 经验：只推 GitHub 让 mirror 自动同步 Gitee，避免本地推 Gitee 与 mirror 并发撞车（见上一条踩坑 2）。

---

---

## 2026-12-03 · 详情页也出英文版（六页中英一一对应）
- 做了什么：`limits.html` 与 `faq.html` 各有静态英文页 `/en/limits.html`、`/en/faq.html`。中文页仍是唯一结构来源，译文集中在 `site/en_texts.py`，生成器 `build_en_pages.py` 换文本/属性/站内链接/JSON-LD，不重写结构；中文页新增 EN 按钮与 hreflang，英文页按钮点「中文」回来。
- 改了哪些文件：`site/en_texts.py`(新)、`site/build_en_pages.py`(新)、`site/en/limits.html`(新)、`site/en/faq.html`(新)、`site/limits.html`、`site/faq.html`、`site/index.html`、`site/en/index.html`、`site/build_en.py`、`site/seo.py`、`site/sitemap.xml`、`site/indexnow.py`、`site/README.md`、`site/SITE-SEO.md`、`.github/workflows/pages.yml`。
- 怎么验证的：`build_en_pages.py --check` 无未译中文、`build_en.py --check`、`seo.py --check`（6 页 / 6 条 sitemap）全过；sitemap XML 与英文页 JSON-LD 均可解析；1440 与 500 宽实渲染截图逐块目视（中英六页，表格/导航/页脚正常）；线上四页与 sitemap 均 200，title/canonical/hreflang/JSON-LD 正确；pages/selfcheck/mirror-gitee（`7035c45`）全 success，邮箱无失败通知；IndexNow 提交 6 条 URL，两端点均 200。
- 踩坑 1：生成器第一版用「替换第一块 JSON-LD 再删剩余块」，删掉了刚插入的英文块；改成先删全部中文块，再在 `</head>` 前插入英文块。
- 踩坑 2：推送最后一次交接记录时，本地 Gitee 推送与 mirror-gitee 流水线撞在一起，流水线 exit 128、收到失败邮件；两端内容实际已一致。改用「只推 GitHub，让 mirror 自己推 Gitee」重跑，避免并发推同一远端。
- 本次未做，留待下次：暂无已知遗留；若中文详情页再加新段落，需同步在 `en_texts.py` 补译文，否则 CI 会拦下。

---

## 2026-12-03 · 英文页换成英文截图
- 做了什么：英文页 `/en/` 的界面截图、打码前后示例、分享封面全部换成英文版；`build_en.py` 增加资源映射（`assets/x` → `../assets/x-en`），图片 `alt` 改由 `data-i18n-alt` 提供并随语言切换。
- 新增资产：`hero-app-en.webp`、`platform-windows-en.webp`、`platform-android-en.webp`、`wipe-before/after-en.jpg`、`demo-doc-en.png`、`og-cover-en.png`（复用 `docs/img/shot/*-en-light.webp` 与 `docs/img/对比_打码*_en.png`、`comparison-en.png`）。
- 新增 `dev/make_og_cover.py`：无头 Edge 渲染 1200×630 分享封面，中英各一张，顺手修掉旧封面上的过期域名 pdf-site。
- 改了哪些文件：`site/index.html`、`site/en/index.html`、`site/build_en.py`、`site/README.md`、`site/og-cover.png`、`site/assets/*-en.*`、`dev/make_og_cover.py`。
- 怎么验证的：`build_en --check` / `seo --check` 通过；1440 宽分段实渲染目视（首屏主视觉、SCREENS、RESULT、下半部分全英文）；线上 `/en/` 及 4 个 `-en` 资产均 200，og:image 指向 `og-cover-en.png`；pages/selfcheck/mirror-gitee 全 success，邮箱无失败通知；IndexNow 4 条 200。
- 本次未做，留待下次：微信赞赏码仍是中文图（微信支付场景，判定保留）；`limits.html` / `faq.html` 仍只有中文。

---

## 2026-12-03 · 官网中英双 URL + 英文静态页
- 做了什么：英文正文从 JS 字典里搬进静态 HTML——新增 `site/build_en.py` 从 `I18N.en` 生成 `site/en/index.html`；语言按钮改为跳转 `/` 与 `/en/`；两页互标 hreflang，sitemap 增 `/en/` 并用 xhtml:link 互标；`seo.py` 覆盖英文页，`pages.yml` 增加英文页同步检查。
- 同时修掉了语言混用：Support 与「详细说明」两块补 `data-i18n`，中文页不再出现英文句子，英文页也不再出现中文段落；修正 en 字典里残留的中文样例（性别年龄、命名示例）。
- 改了哪些文件：`site/build_en.py`(新)、`site/en/index.html`(新)、`site/index.html`、`site/seo.py`、`site/sitemap.xml`、`site/README.md`、`site/SITE-SEO.md`、`.github/workflows/pages.yml`。
- 怎么验证的：`build_en.py --check` 幂等、`seo.py --check` 4 页一致；中英页标签数完全相同（222 div/30 section/124 p）；1440 与 500 宽实渲染截图逐块目视；线上 `/` 与 `/en/` 均 200，title/canonical/hreflang 正确；pages、selfcheck、mirror-gitee 三个 workflow 全 success，邮箱无失败通知。
- 本次未做，留待下次：`limits.html` / `faq.html` 仍只有中文，英文页的这两处入口标注了「(Chinese)」；是否补英文子页待定。

---

## 2026-12-02 · Release 双语补全 + 发布时间标注规则
- 做了什么：两端各 28 条 Release 全部补「发布时间」标注（日/时/分三级精度，按北京时间），顶部统一 `**发布时间：…** ｜ **中文** ｜ [English](#锚点)`；补写 GitHub/Gitee 的 v1.4.1、v1.4.0、v1.3.0 与 Gitee v1.4.7.1 的 English 段，修正失效锚点。
- 改了哪些文件：新增 `dev/release_stamp.py`（发版时自动算时间标注、更新旧版保留原日期）+ `dev/test_release_stamp.py`（6 例全绿）；`dev/publish_github_release.py` 与 `dev/sync_gitee_releases.py` 接入；`docs/06-发布Release操作指南.md` 写清精度规则。
- 怎么验证的：56 条 English 锚点校验全部可跳转；6 项时间戳测试全绿；GitHub 28 条 API 复核已全带标注。
- 本次未做，留待下次：无。

---

## 2026-11-30 · 发版 v1.4.10.3（官网地址统一 + 更新弹窗去噪）
- 做了什么：三端出包发 1.4.10.3。内容是官网换地址后的收尾（程序内 `SITE_URL` 与安卓常量已在上一提交改好）加一个更新弹窗修复——发布正文里「升级需手动下载」的段落不再被当成更新条目列出来。
- 改了哪些文件：`pdfmask_update.py` + `ReleaseDigest.kt`（同改跳过规则：含升级/手动下载 **且不含变更动词** 才跳）、两端各加 2 条回归测试、三处版本号、`CHANGELOG.md`、`llms.txt`、`site/index.html`（16 处版本与下载链接）、`site/llms.txt`。`RELEASE-NOTES.md` 在 `release/` 下，按惯例不入库。
- 怎么验证的：自检 20 项全绿（第 13 项转绿）；安卓单测通过；exe 属性 1.4.10.3 且 SHA256 与本机副本一致、冒烟 263 项无残留；本机页面实测官网显示新地址、被强杀后 `prevCrashed=false`；GitHub 5 个附件齐全（含 CI 的 AppImage 88.28MB），Gitee 三端 ✅。
- 踩到的坑：Gitee **附件总配额 1GB**，发版时 exe 传不上去（已占 630MB）。跑 `sync_gitee_releases.py --prune-old-assets` 清掉 v1.4.9.1/1.4.10.0/1.4.10.1 的附件（正文保留并自动补「去 GitHub 下载」说明）后重跑发布即成功，现占用 345MB。以后每次大版本前先看一眼配额。
- 本次未做，留待下次：手机（无线调试端口 39963 已失效、mdns 也发现不到）尚未装 1.4.10.3，等用户开无线调试给新端口。

## 2026-11-30 · 官网地址统一到 /pdf-privacy-masker/
- 做了什么：GitHub Pages 已从 `/pdf-site/` 迁到主仓库 `/pdf-privacy-masker/`（远端已有 `site/` 与 pages.yml）。把代码与文档里残留的旧地址全部换新，共 13 处：`pdfmask.py` 的 `SITE_URL`、安卓 `OFFICIAL_SITE` 与关于面板显示文本、README 中英双语链接 + shields 徽章（文案改 `pdf--privacy--masker`）、`docs/01`、`docs/02`、`llms.txt`、CHANGELOG、本文件。
- 未改：`site/` 里描述「本站原在独立仓库 pdf-site」的 3 处历史沿革（改了反而是错的）；`release/` 里旧版发布正文（历史存档）。
- 验证：全仓库已无可点击的旧链接；安卓 `compileDebugKotlin` 通过；GitHub/Gitee 远端 HEAD 均 `f1c8b0c`。
- 本次未做，留待下次：程序内 `SITE_URL` 已改但**未出包**，已装的 1.4.10.2 仍指旧地址（会跳转，不影响使用），下次发版自然带上。
- 顺带发现（未修）：`dev/selfcheck.py` 第 13 项红——1.4.10.2 正文里「需要手动下载这一次」标题含「下载」，被 `parse_digest` 当成更新条目列进弹窗，需让解析跳过下载/校验章节。

## 2026-11-29 · 发版 v1.4.10.2（更新检查翻页 + 崩溃误报）
- 做了什么：把上一轮两个误报修复正式发出——`1.4.10.2` 三端出包，GitHub Release 3 包 + 2 校验（CI 自动出 AppImage），Gitee 同步 5 个附件；本机副本与本机手机均已覆盖升级。发布正文写明「从 1.4.10.1 及更早版本升级必须手动下载一次」。
- 改了哪些文件：`pdfmask.py`、`android/app/build.gradle.kts`、`version_info.txt`（三处 1.4.10.2）、`llms.txt`、`CHANGELOG.md`、新增 `release/v1.4.10.2/RELEASE-NOTES.md`。
- 怎么验证的：exe 属性 1.4.10.2 / SHA256 与本机副本一致，冒烟 263 项打码无残留；手机 `versionCode 1041001→1041002` 覆盖安装成功、`firstInstallTime` 未变（数据保留）、无 crash 日志；Gitee 三附件字节数与本地完全一致（49244591 / 92563960 / 78141838）；新逻辑实测能从 1.4.10.1 查到 1.4.10.2。
- 本次未做，留待下次：旧版客户端仍看不到本版（第一页只到 v1.4.8.0，必须手动下一次），这是设计使然，不是新问题。

---

## 2026-11-29 · 崩溃提示过敏：正常退出被误报成崩溃
- 做了什么：桌面端判据原本是「上次会话最后一行不是『程序正常退出』就判崩溃」，于是关控制台窗口、任务管理器结束进程、关机、系统清后台全被当成崩溃，下次一开就弹「去看日志」。改成「上一会话日志里真的写了 FATAL 才算崩溃」（与安卓一致），ERROR / 被强杀都不算；另外同一个崩溃只提示一次（桌面 `crashSeen` 设置 + `/api/logs/crash_seen`，安卓 `seenCrashSession`），转屏 / 刷新页面 / 切回前台不再重复弹。
- 改了哪些文件：`pdfmask_log.py`（`_detect_prev_crash`）、`pdfmask.py`（`crashSeen` 设置 + 接口 + meta）、`pdfmask_webui.py`、`android/.../App.kt`、`AppPrefs.kt`、`ui/LogDialog.kt`；新增 `dev/test_crash_detect.py`、`android/.../AppPrefsCrashTest.kt`，`dev/selfcheck.py` 加第 20 项。
- 怎么验证的：`test_crash_detect.py` 6 项全过（正常退出 / 被强杀 / ERROR / 只有最后会话算数 / 提示一次）；selfcheck 20 项全绿；安卓单测 136 个全过。
- 本次未做，留待下次：没升版本、没出包（用户明确说先别动），改动只在仓库里。

---

## 2026-11-29 · 日常排查：修「检查更新查不到新版」
- 做了什么：发现并修掉更新检查只看第一页的 bug——Gitee 的 releases 是旧→新排的、接口写死 `per_page=20`，仓库有 26 个版本时程序认定最新是 1.4.8.0，用户点「检查更新」永远「已是最新」（不报错、不弹窗）。两端同时改成「取满一页才翻页、最多 5 页，翻页失败不判死」。
- 改了哪些文件：`pdfmask_update.py`、`android/.../Updater.kt`、`dev/test_update_paging.py`（新增）、`dev/selfcheck.py`（第 19 项）、`android/.../UpdaterTest.kt`；顺带修 `UiShotTest.kt`（少 `onShowLogs`，安卓单测整体编译不过）、`pdfmask_ocr.py`（1 像素高页面刷 numpy 警告）。
- 怎么验证的：`selfcheck` 全绿（含新第 19 项）；安卓单测 135 个全过（需 `-Dorg.gradle.jvmargs=-Xmx2048m`，默认堆会崩）；真实调用 Gitee 已能查到 1.4.10.1（`hasUpdate=true`）。
- 本次未做，留待下次：未升版本、未出包——**旧版客户端各自跑着旧代码，看不到任何新版本**，这版修复必须靠手动下载一次才能到达用户，发版时正文要写清楚。

---
