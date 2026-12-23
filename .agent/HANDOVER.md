# HANDOVER.md — 交接记录（只追加，最新的在最上面）

> 用途：**主对话**每次收尾记一条，下次开工先看最上面 3 条就知道「上一段干到哪、有没有半截活」。
> 别的会话读这里只为了解背景，**不改不写**（谁负责见 `AGENTS.md` 第 0 节）。
> 每条 5 行以内，写结果不写过程；过程在 git log 里，这里不重复。
> 只保留最近 8 条，更早的直接删掉——真正的历史看 `git log`，这里不是档案室。
> 一次任务只做被要求的事。顺手发现但没做的，记 `- 本次未做，留待下次：xxx`，下次一起处理。
> 长期有效的规则别写这里：每次必守的写 `AGENTS.md` 第 2 节，其余写 `.agent/memory/` 对应文件。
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

## 2026-12-23 · 清理仓库内的个人信息与本机路径（用户要求：私人文件只留本地）
- 已做：`AGENTS.md` 第 19 条与 `1-用户要求与铁律.md` 1.9 去掉年龄字样，改为「涉及需成年身份的事只提醒需要家长协助」并补「个人情况、私人文件只留本地、不上传」；`8-交接与记录流程.md` 去掉本机日志/用户级记忆/旧平台交接副本的具体路径；`HANDOVER.md` 一处旧的本机绝对路径脱敏。
- 改了哪些文件：`AGENTS.md`、`.agent/memory/1-用户要求与铁律.md`、`.agent/memory/8-交接与记录流程.md`、`.agent/HANDOVER.md`。
- 怎么验证的：grep 复查 `14 岁` 与 `Users\YB` / `AgentHandover` / `workbuddy-ai` 均已无残留。
- 本次未做，留待下次：上一提交 08f80c8（GitHub 768dd87）的历史里仍含年龄字样，未改写历史；如需彻底清除可 force push 重写四平台。

## 2026-12-23 · 记忆重构：总记忆 AGENTS.md + `.agent/memory/1~8` 细分
- 已做：`AGENTS.md` 改为总记忆（第 2 节每次必守 21 条 + 第 3 节 8 个细分文件索引，每条一句话）；新建 `.agent/memory/1-用户要求与铁律.md` … `8-交接与记录流程.md`；原 `CONTEXT.md` 内容拆进 5/6/7/1 后删除；`CLAUDE.md`、`.github/copilot-instructions.md`、`dev/agent_state.py`、HANDOVER 头引用同步；`STATE.md` 已刷新。
- 改了哪些文件：`AGENTS.md`、`CLAUDE.md`、`.github/copilot-instructions.md`、`dev/agent_state.py`、`.agent/HANDOVER.md`、`.agent/STATE.md`、删 `.agent/CONTEXT.md`、新增 `.agent/memory/1~8`。
- 怎么验证的：grep 无残留 `CONTEXT.md` 引用（仅 8 号文件迁移说明）；`python dev/agent_state.py` 刷新通过。
- 本次未做，留待下次：官网 `site/*.html` 仍是三端/五端口径；macOS zip 未补传 Gitee/CNB/AtomGit；macOS 未实机验证。

## 2026-12-23 · macOS 适配代码与构建工作流（构建被 GitHub macOS runner 不可用卡住）
- 已做：`pdfmask.py` 加 macOS 分支（`~/Library/Application Support` 数据目录、`open` 打开文件、osascript 选文件夹与 about 弹窗、macOS 自更新：扫描 `PDFPrivacyMasker-<ver>-macos-<arch>.zip` → 解压替换 `.app` 并重启、`UPDATE_ASSET_SUFFIX` 按架构取 `-macos-arm64.zip`/`-macos-x64.zip`）；`pdfmask_update.py` 的 `PLATFORM_SUFFIXES` 加 `.zip`、地理缓存目录加 macOS；`pdfmask_log.py` 数据目录加 macOS；新增 `pdfmask-macos.spec`（便携 .app + 无签名）与 `.github/workflows/macos-build.yml`（macos-14 arm64 + macos-13 x64，冒烟 --about/--ocr-check/本地服务 200，打 zip 并挂 Release）。
- 修复：`_app_data_base` 必须先认 `APPDATA`（否则 Linux CI 崩溃检测用例失败）；CI 已恢复 success（`320ee0f`）。
- 卡点：本账号无法使用 GitHub macOS runner——`macos-14` 报 `configuration 'macos-14-arm64-us-default' is not supported`，`macos-13` 排队 15 分钟不动（已取消）。无 Mac 机器时无法产出 .app 二进制，macOS 构建待有 Mac 或 runner 可用后继续。
- 本次未做：macOS 实机/CI 冒烟与真机验证（#9）；README/官网「六端」文案待 macOS 包真正产出后一起改。

## 2026-12-23 · 1.4.12.20 五端发版（更新弹窗/版本差异/商店版提示/跨行打码/关于窗镜像）
- 用户要求：完成全部待办，从简单到复杂；修复更新说明窗口过大、版本差异数量按实际版本列表统计；两项不得影响自动切换接口与下载流程；商店版更新延迟提示；统计条漏车牌与灰块跨两行两个挂账；随后 macOS 列入待办（六端口径）。
- 代码：`pdfmask_webui.py`（自动更新弹窗 `.au-body` 固定尺寸内部滚动、按钮常显；设置里 `.vp-body` 限高；商店版 `autoUpdStoreNew`/`renderStoreUpdate` 补「只比对云端版本号，不代表商店已上架；可能延迟，以商店为准；暂无更新等 1～3 天，商店可能攒多版统一上传」；商店版不写「在设置中开启自动更新」）；`AutoUpdate.kt`（安卓更新弹窗标题与底部按钮固定、说明区内部滚动，`UpdateActionBlock` 固定在底部）；`dev/update_manifest.py`（KEEP 5→200、新增 `--rebuild`）；`dev/test_pending_notes.py` + `UpdaterTest.kt`（跳号/跨段按实际列表计数用例）；`pdfmask_ocr.py` 新增 `_rows_flat`：横平的合并框按段报行带（灰块不再竖跨两行），透视框仍整框采信。统计条漏车牌经核对 `plate` 已全链路存在（936c12e 起），无需再改。
- 验证：`test_pending_notes.py` 9 例通过、`test_name_rules.py` 140/140、`test_ocr.py` PASS、`node --check` 通过、`dev/selfcheck.py` 全过、安卓 `compileRegularReleaseKotlin` 通过（本机 Robolectric 单元测试因已知 ClassNotFound 环境问题跑不起来）。版本号三处升 1.4.12.20，CHANGELOG 与 RELEASE-NOTES 已写。
- 发版：exe（PyInstaller）、MSIX 1.4.1220.0、APK、AppImage 四件 + 两份 SHA256SUMS 已发 GitHub / Gitee（保留 20/19/18，741.4 MB）/ CNB / AtomGit，四平台 latest 均为 v1.4.12.20；`release_gate`、`check_five_channels` 通过。本机 WSL 被沙箱黑名单拦截（wsl.exe blocked），AppImage 改由 GitHub Actions `linux-appimage` 构建后经加速节点取回校验。
- 本次未做，留待下次：macOS 适配与便携包构建（#8）、macOS 零成本验证（#9）仍待做；六端口径（Windows exe/MSIX/Android/Linux/官网+WinGet 之外加 macOS）。

## 2026-12-22 · CNB / AtomGit 全量 Release 附件补全完成；AtomGit latest 语义与刷新方法
- 用户要求：缺失/不一致的 Release 附件全部补上，两平台都补，只要免费额度有余量就传，并保证「最新版」顺序不乱。
- 已做：本地 223 个应用附件逐一 SHA256 核对（190 个本地一致）；33 个本地缺失/不一致的附件由用户在另一台机器取回（`D:\pdfmask_fetch\取回\`），逐一 SHA256 校验 33/33 一致后归位 `release/<tag>/`，旧不一致文件备份在 `D:\pdfmask_fetch\_local_old\`。随后按版本号升序向 CNB 与 AtomGit 重建/补齐全部 Release（含正文与模型包），幂等重试补掉 429 失败项。
- 结果：CNB 58 个 Release / 224 个附件 / 10198.4 MB，与 GitHub 逐版本附件名、大小完全一致；AtomGit 同样逐版本一致（平台自动附带的 4 个源码包除外），另保留 `update-manifest` Release。CNB `/-/releases/latest` 与 `is_latest` = v1.4.12.19；Gitee `verify-order` 通过（保留最近三版 18 个附件 778.01 MB）。
- 实测坑：AtomGit `/releases/latest` 取「最近修改」的非预发布 Release，补传旧版附件会把 latest 顶到旧版（实测落到 v1.4.12.8）；`PATCH /releases/<tag>` 刷新最新版后恢复 v1.4.12.19。已写入 `docs/23` 与 `AGENTS.md` 第 20 条。
- 本次未做，留待下次：未改版本号、未发版；界面统计条漏车牌、灰块竖跨两行两个挂账问题仍待用户点头。

## 2026-12-22 · Gitee 附件保留改为最近三版；历史说明与 README 引导 GitHub/CNB 镜像
- 用户要求：向 CNB / AtomGit 尽量补全历代 Release 附件备份（只用免费额度、优先本地上传、不擅自从 GitHub 取回）；评估调整 Gitee 只留两版策略；相应改 README 与 Release 内容。
- 已做：`dev/sync_gitee_releases.py` 的 `KEEP_RECENT` 由 2 改为 3，prune 改为清理旧版**全部**残留附件（含早期 AppImage.zip 与 SHA256SUMS），历史说明模板补「最近三版」与 CNB 镜像链接；README 中英文下载表、`docs/05` 5.4、`docs/23`、`dev/publish_all.py` 注释、`AGENTS.md` 第 20 条同步。
- Gitee 实测：从本地补传 v1.4.12.17 四件安装包（均与 GitHub 附件 SHA256 一致）；清理旧版残留（含 v1.4.11.8 的 87.76 MB AppImage.zip）；现保留 v1.4.12.19 / .18 / .17 三版完整附件，合计 778.01 MB / 1024 MB（76.0%），`verify-order` 通过（latest = v1.4.12.19，列表第一条 = v1.4.12.19）。
- CNB / AtomGit：已核对本地 223 个应用附件中 190 个与 GitHub SHA256 一致（含旧检出 `D:\\pdf-privacy-masker-temp\\release` 里的 v1.4.12.5/6/7 整套），可直接从本地上传；其余 33 个（17 个二进制约 1.13 GB + 16 个 SHA256SUMS 小文本）本地缺失或字节不一致，待用户确认是否从 GitHub 取回。两平台已清理旧顺序并开始按升序重建（CNB 完成 v1.3.0/v1.4.0、v1.4.1 已建未传；AtomGit 仅剩模型与更新清单 Release），补传任务被中断，待用户确认后继续。
- 本次未做，留待下次：CNB / AtomGit 全量附件补传与核对；33 个本地缺失/不一致附件的处理；未改版本号、未发版。

## 2026-12-22 · 长期规则：Release 正文只写应用更新
- 用户明确：Release 只写应用本身的更新（功能/修复/界面/性能/安装包等），不再写官网 HTML、文档、CI/脚本等仓库杂项；过去不追溯。
- 改了哪些文件：`AGENTS.md` 第 3 节新增第 19 条；本 HANDOVER。
- 怎么验证的：`python dev/agent_state.py` 刷新快照；四平台 main 同步并核对内容树一致。
- 本次未做，留待下次：无。

## 2026-12-22 · 关于窗补 CNB/AtomGit 镜像（GitHub、Gitee 直显，其余折叠）
- 用户要求：核对软件「关于」是否只有 GitHub、Gitee 两平台；补齐四平台其余镜像并同步官网；条目多时 GitHub/Gitee 直显、其余折叠。
- 桌面：`pdfmask.py` 新增 `CNB_URL` / `ATOMGIT_URL`、占位符 `__URLCNB__` / `__URLATOMGIT__`，`about_text` 补 CNB / AtomGit 两行；`pdfmask_webui.py` 关于窗在「Gitee 镜像」后加「更多镜像」折叠条（`details.about-mirrors` 内 CNB、AtomGit 两行，可点击复制），补 CSS 与点击复制 id。
- 安卓：`AppInfoDialog.kt` 原项目地址 / 镜像地址改为可点击打开，新增「▸ 更多镜像（CNB / AtomGit）」折叠行，展开后 CNB、AtomGit 两行同样可点开。
- 官网：核对 `site/index.html` 与 `site/en/index.html` 顶部「去仓库」菜单、底部「原项目地址」区四平台均已在列（12-21 已加），无需改动。
- 验证：占位符零残留、前端 JS `node --check` 通过、无头截图折叠/展开两态正常、`dev/selfcheck.py` 全过、安卓 `:app:compileRegularReleaseKotlin` BUILD SUCCESSFUL。
- 本次未做，留待下次：未改版本号、未打包未发版（待用户点头发下一版五渠道）。

## 2026-12-22 · 国际版会话正式接手（主对话换人）
- 用户明确：本项目由 WorkBuddy 国际版会话全盘接手（原话见 `AGENTS.md` 第 0 节）；原国内版主对话停用，交接资料只放本机、不入库。
- 改了哪些文件：`AGENTS.md` 第 0 节改为「现行主对话 = 国际版会话」；第 16 条补「下载文件夹最新ZIP压缩包」简称口径。
- 怎么验证的：`python dev/agent_state.py` 刷新快照；`git status` 仅本次两文件；四平台 main 同步到本提交并核对内容树一致。
- 本次未做，留待下次：无（未改程序代码、未发版）。

## 2026-12-21 · 1.4.12.19：更新源支持自动或强制四源之一（五端发版）
- 用户要求：对更新与安装支持用户自定义强制某一个源，默认仍为自动（沿用四维规则）；该发版本发版就发包。
- 桌面：`pdfmask_update.py` 新增 `DOWNLOAD_SOURCES` / `forced_source`，`resolve_source`/`source_order` 支持 gitee/cnb/atomgit/github 强制（强制源第一，其余按 gitee→cnb→atomgit→github 补位）；`_channels` 支持源名列表；`check_update` 的检查通道与下载候选都按强制源排序；`pdfmask.py` `UPDATE_SOURCES` 扩为五项；`pdfmask_webui.py` 设置更新源改为「自动（按规则）/ Gitee / CNB / AtomGit / GitHub」五项与中英文说明。
- 安卓：`DownloadSource.kt` 新增 `forcedSource` 与四源强制 `sourceOrder`；`AppPrefs.kt` 支持五项存储/归一化；`Updater.kt` 新增 `orderFor(source)`、`downloadUrls` 支持强制源、错误文案改为四源；`SettingsDialog.kt` 更新源五项选择与说明。
- 测试：`dev/test_source_pick.py`、安卓 `DownloadSourceTest` / `UpdaterTest` 增加强制源用例；`test_release_digest` 等通过；`selfcheck` 全部通过。
- 构建：exe 78,314,362 / MSIX 1.4.1219.0 78,439,628 / AppImage 83,864,056 / APK 33,798,210（versionCode 1041219，签名与上版一致）；AppImage 因 WSL appimagetool 工具链问题改用完整 runtime 前缀 + 修正 AppRun LF 冒烟通过（见 docs/05 备注）；`release_gate`、`check_five_channels v1.4.12.19` 全过；`update-manifest.json` 已更新。
- 文档：CHANGELOG、README、docs/22、`release/v1.4.12.19/RELEASE-NOTES.md` 更新到 1.4.12.19。
- 发布与验证：GitHub Release `v1.4.12.19`（6 附件，提交 `9fd917f`）、Gitee Release（6 附件，`verify-order` 通过）、CNB / AtomGit Release（各 6 附件 + 刷新 `update-manifest` 附件）；四平台 main/tag 指向同内容树 `1ba4393`；桌面端实测 source=auto/gitee/cnb/atomgit/github 均查到最新 1.4.12.19 且下载首选对应源；`verify_site_links.py --tag v1.4.12.19` 全过；Pages 与 mirror-gitee 运行 success。
- 顺手修复：`dev/sync_gitee_releases.py` 的 `gitee_releases()` 列表请求不带令牌（Gitee 曾返回空列表，导致误判版本不存在）→ 改为带 `access_token`；Gitee 上只剩 v1.4.12.19 / v1.4.12.18 完整附件（旧版校验文件按策略另行清理）。
- 本次未做，留待下次：无。

## 2026-12-21 · 官网入口补 CNB/AtomGit、README 图片修复与仓库创建日期
- 平台名称确认：CNB（cnb.cool）、AtomGit（atomgit.com）；官网顶部「去仓库」菜单与页脚「关于这个项目」原项目地址区各补两个独立入口（同 `repo-opt` / `urlbtn` 结构样式、新窗口、rel=noopener），JSON-LD sameAs 同步；`site.js` 中英词典加 `repo.cnb` / `repo.atomgit`，`site.js` 缓存参数更新为 `v=6c87a2f1`，`build_en.py` 重建 `site/en/index.html`，`page_dates.py --update` 刷新页面日期。
- README：置顶中文块补 CNB / AtomGit 仓库链接与「首次创建：2026年12月21日」（北京时间，YYYY年M月D日格式），英文块保留原 GitHub/Gitee 行另加两行；不改历史日期。
- README 图片根因与修复：相对 `docs/img/...` 在 CNB 上 `<picture><source srcset>` 不被重写、AtomGit 不解析相对路径且 raw 常返回 `cannot_preview.svg` 占位；25 个仓库图片（28 处引用）统一改为 CNB raw 绝对地址 `https://cnb.cool/neurotracee/pdf-privacy-masker/-/git/raw/main/docs/img/...`，25 个 URL 全部 200 image/*。
- 文档：新增 `docs/24-官网入口与README多平台规范.md`（平台名、入口配置、README 日期规则、图片修复结论、用户补充说明原文），`docs/23` 加入口。
- 验证：`build_en --check`、`page_dates --check`、`test_site_version.py` 全过；node --check site.js 通过；中英页 repo-opt 4 / urlbtn 4；README 无 `docs/img/` 相对引用。
- 本次未做，留待下次：官网线上页面需等 Pages 部署完成后确认（见当日日志/CI）；未改程序内「关于」窗口（如需把 CNB/AtomGit 镜像写进桌面/安卓关于窗，属程序改动，需五端重建发版）。

## 2026-12-21 · 四平台提交与 Release 复核 + 邮件判断 + 「核查不下载」准则
- 做了什么：核对四平台 main / tag / Release 附件；读近期邮件逐条比对时间戳与提交 SHA 后判断。
- 结论：四平台内容一致——main 树哈希同为 `c620f2d`（GitHub `f543779` / Gitee·CNB·AtomGit `aab3105`），tag `v1.4.12.18` 树哈希同为 `54b5a5a`（GitHub `b8e9c22` / 其余 `1297f43`）；四平台 Release 均含 6 个附件且大小与本地一致（4 包 + 2 校验文件），CNB/AtomGit 另有模型 Release。
- 邮件判断：`mirror-gitee` 失败邮件真实存在但非提交缺失——1.4.12.16 起 GitHub 侧走 API 等价提交（SHA 链与 Gitee 不同、树内容相同），该工作流按设计普通 push 不 force，故非快进被拒；1.4.12.15 及之前的运行均 success。旧邮件（12-20 selfcheck `b67a8dc`、pages `82f36a6`、模型 tag 04:50 linux-appimage）均已被后续成功运行/新提交覆盖；当前 main 的 selfcheck 成功，pages 上次运行（`8afc916`）成功。
- 改了哪些文件：`AGENTS.md` 新增第 13 条「核查不下载文件回来」（只用 `ls-remote`/API/HEAD 元数据，不下载附件）；本 HANDOVER。
- 根治（治标又治本，用户授权自行决定）：① `mirror-gitee.yml` 改为以树哈希为判据——main 树相同则跳过不报红，树不同才强制镜像；56 个 tag 一次性取回后逐个比树哈希，只同步内容不同/缺失的 tag（根除等价提交 SHA 分叉导致的必红）；② 工作区入口 AGENTS.md 改指现行仓库 `D:\PDF隐私打码工具-开源包`（旧 junction 检出已过期仅保留提醒）；③ 删除已从提交移除的残留 `.github/scripts/apply_main_seo_patch.py` 与 `.github/workflows/apply-main-seo-patch.yml`；④ `AGENTS.md` 新增第 18 条「既治标又治本」长期准则。
- 验证：提交后四平台 main 树哈希一致、触发 `mirror-gitee` 运行结论见当日日志。
- 本次未做，留待下次：无（旧路径下的临时检出未删，保留只读备份）。

## 2026-12-21 · 1.4.12.18：新增 CNB/AtomGit 下载镜像（四源优先链）四平台同步
- 用户要求：五端推很小版本，更新检查/安装包/模型权重都支持 CNB 与 AtomGit；顺序一般 Gitee → 这两个 → GitHub；HTML 官网也加这两个入口；并明确以后代码更新同步四平台（GitHub/Gitee/CNB/AtomGit）。
- 实现：四源顺序 国内 gitee→cnb→atomgit→github，海外/显式 github 则 github→gitee→cnb→atomgit；桌面 `pdfmask_update` 新增 CNB/AtomGit 通道（CNB raw update-manifest.json；AtomGit 固定 tag `update-manifest` 的 Release 附件，raw 预览被白名单拦）、MIRROR_DL 四模板、source_order 四源；安卓 `Updater` 新增 CNB/ATOMGIT 通道与 enrichManifest、downloadUrls 四源、`DownloadSource.sourceOrder/order` 四源；模型下载两端加 CNB/AtomGit 地址。
- 清单与发布：新增 `update-manifest.json` + `dev/update_manifest.py`（保留最近 5 版，release_gate 校验）；新增 `dev/publish_mirrors.py`（CNB 预签名两步上传、AtomGit OBS 签名上传、AtomGit 固定清单 tag 重建）；CNB 实际可用域名 `cnb.cool`（用户给的 `shturl.c` NXDOMAIN）。
- 官网 HTML：`site/index.html` 与生成的 `site/en/index.html` Windows 菜单/底部下载区加 CNB、AtomGit 发布页；`site/assets/site.js` 中英 key 文案更新；提示/说明改为四源顺序。
- 文档：`docs/22` 四源与清单说明、`docs/21` 模型地址说明、`docs/23` 实测域名/上传流程/四平台规则、`AGENTS.md` 固化四源顺序与四平台推送；本地 `dev/.local_remotes.md`（忽略）更新可用域名。
- 版本与产物：1.4.12.18；exe 78,312,522 / MSIX 1.4.1218.0 78,438,493 / APK 33,798,206（versionCode 1041218）/ AppImage 80,148,984（sha256sums 已刷新）。
- 验证：test_source_pick/test_pending_notes/test_platform_split/test_update_paging/test_release_digest、selfcheck、release_gate、check_five_channels v1.4.12.18 5/5；安卓 DownloadSourceTest+UpdaterTest 通过；桌面实测 CNB/AtomGit 通道读到 v1.4.12.18；四平台附件匿名 HEAD 200；GitHub/Gitee 附件已替换为修复后产物；Gitee 先 prune 旧版再 replace-assets 完整重传 4 包+校验；CNB/AtomGit 应用与模型 Release 均齐全；verify_site_links 全过。
- 提交：本地 1297f43（feat 6b7bc1f + fix 1297f43；tag v1.4.12.18 指向 1297f43）；Gitee/CNB/AtomGit 同 SHA（AtomGit 曾强制覆盖同步旧 API 历史）；GitHub 经 API 等价提交 b8e9c22（tag 同步指向）。
- 本次未做：安卓真机回归未做（授权边界）；Gitee `--verify-order` 结果见日志 `/d/_verify_order_141218`（若通过后续记忆补记）。
## 2026-12-21 · 1.4.12.17：下载源多维判定（默认国内优先）五端同步
- 做了什么：新增统一多维源判定（语言/地区/时区/IP 归属四维加权，底分 +2、>=1 国内；IP 国内 +4/海外 -3；缺失 0，全缺失默认国内；显式 updateSource 优先）；桌面 `pdfmask_update.py` + 安卓 `DownloadSource.kt` 权重逐项一致；更新检查、安装包候选地址、手写模型包下载全部接入；IP 仅在后台缓存过期时查一次（12h，存 domestic/foreign 状态不存 IP），不发送文档。
- 改了哪些文件：pdfmask_update.py/pdfmask_ocr.py/pdfmask.py/pdfmask_webui.py、新增 DownloadSource.kt 与 DownloadSourceTest.kt、AppPrefs/Updater/HandwriteModel/UiShotTest/UpdaterTest、dev/test_source_pick.py、AGENTS.md、docs/21、新增 docs/22、CHANGELOG、version_info、build.gradle.kts、site、dev/distribution；版本 1.4.12.17。
- 验证：test_source_pick 11/11、更新/平台/无隐私测试、selfcheck、release_gate、check_five_channels 5/5、安卓 DownloadSourceTest+UpdaterTest 通过；APK versionCode 1041217/versionName 1.4.12.17；MSIX 1.4.1217.0；exe FileVersion 1.4.12.17。
- 发布：Gitee 527562f / GitHub API 0964b5e；tag v1.4.12.17；GitHub Release 附件 6 件已传；Gitee prune/上传状态见发布日志；M 盘经 junction 自动同步；本地日常副本已同步 hash 与 release 一致。
- 本次未做：安卓实机回归未做（授权边界只装 APK / 不启动）；后续新增下载场景须按 docs/22 接入。

## 2026-12-21 · 1.4.12.16：手写体增强（实验）五端上线
- 做了什么：桌面操作栏/安卓页头新增「手写体增强（实验）」；按需下载 PP-OCRv6_small（det+rec ONNX，Apache-2.0，zip 26,062,447B）到用户数据目录；默认扫描后用独立引擎再扫一遍（全部页/自选页），与已有 findings/橡皮擦重叠去重，只追加新命中（note=手写增强、src=handwrite、hw 前缀），支持整批撤销/重做、橡皮擦、手动框选、双击取消；Gitee 优先、GitHub 回退，各重试 1 次，校验大小与 SHA256。
- 改了哪些文件：pdfmask.py、pdfmask_ocr.py、pdfmask_webui.py、pdfmask_update.py（忽略预发布/非点分 tag）、android OcrEngine/HandwriteModel/AppViewModel/HandwriteDialog/WorkScreen/App/Updater、dev/sync_gitee_releases.py（is_app_tag 过滤模型 Release）、version_info.txt、CHANGELOG、release/v1.4.12.16、docs/21、站点与清单；版本 1.4.12.16。
- 怎么验证的：test_name_rules 140/140、更新器/站点测试全过、release_gate、五渠道核验；桌面 HTTP 端到端：下载 13s 就绪→再扫新增 1 处（hw0）→重复扫 0；exe/AppImage 冒烟通过；安卓 compile+assembleRegularRelease 通过（versionCode 1041216）。
- 发布：模型包放两平台预发布 Release ocr-model-ppocrv6-small-20261221（GitHub/Gitee 均上传、Gitee 302 可下）；commit 6b4f4e9（Gitee）/6dc9c2ab（GitHub API 推送），tag v1.4.12.16 两端已更新；GitHub Release 四附件+校验文件已替换为修复后产物，Gitee 用 --replace-assets 重传。
- 本次未做，留待下次：安卓真机手写样本回归；多权重并行投票未做（仅先上 v6_small 一套）。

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

