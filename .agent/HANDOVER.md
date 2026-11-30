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

## 2026-11-28 · 新增 llms.txt
- 做了什么：按 llmstxt.org 约定加 `llms.txt`（61 行）：一句话定位、适用场景、可直接引用的事实（离线/无需大模型/不可还原/三端同规则/原文件只读/AGPL-3.0）、三端安装方式、文档索引、常见问题简答、英文摘要。
- 怎么验证的：GitHub contents API 取到 6213 字节；Gitee raw 302 正常跳转。
- 本次未做，留待下次：README 未加指向 llms.txt 的链接（避免动首页排版），需要时再说。

## 2026-11-28 · 发版 v1.4.10.1（三端官网入口）
- 做了什么：补丁版 1.4.10.1 三端出包并发布：GitHub Release 3 包 + 2 校验文件；CI 出 AppImage 后经 akams 加速站分段取回（44 秒 / 校验通过）→ 上传 Gitee，Gitee 三端附件核对 ✅。
- 改了哪些文件：`pdfmask.py`、`android/app/build.gradle.kts`、`version_info.txt`（三处 1.4.10.1）、`CHANGELOG.md`、`release/v1.4.10.1/RELEASE-NOTES.md`（gitignore 外的产物不入库）。
- 怎么验证的：本机 exe 属性 1.4.10.1/1.4.10.1；手机 versionName=1.4.10.1；两处 Release 附件齐全。
- 本次未做，留待下次：无（本机 exe 与手机 apk 均已装入 1.4.10.1）。

## 2026-11-28 · 重打 Windows 包并替换本机副本
- 做了什么：按当前源码重打 `dist/PDF隐私打码工具.exe`（含官网入口），同步到 `C://Users//YB//PDF隐私打码工具//PDF隐私打码工具.exe`，旧版存 `_old\PDF隐私打码工具-1.4.9.1.exe`。
- 怎么验证的：从 exe 内解出 `pdfmask_webui` 模块常量，含 2 个 `__SITE__`、`aboutSite`、`footSite`、「官方网站」；文件属性 FileVersion / ProductVersion 均为 1.4.10.0。
- 注意：本机原先那份是 1.4.9.1，这次顺带把 `version_info.txt` 的固定版本号修对了。
- 本次未做，留待下次：Linux AppImage 仍为 11-24 旧包（本机无 Linux/WSL/Docker，只能在 CI 打），需下次发版或补丁版重出。
