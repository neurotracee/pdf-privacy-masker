# 商店版改造边界与 Release 策略

> 本文回答两件事：① Windows 商店版（MSIX）与 Android F-Droid 版（FD）改造分别涉及哪些模块、配置和行为边界；② 这两个特殊版是否应作为附件上传到 Gitee/GitHub 的 Release。
> 官方规则核对日期：2026-12-10。Windows 商店版更新入口已于 2026-12-11 按第 1 节方案实施，见第 5 节。
> 依据：[Microsoft 分发路径](https://learn.microsoft.com/en-us/Windows/apps/package-and-deploy/choose-distribution-path)、[微软商店自动签名](https://learn.microsoft.com/zh-tw/windows/apps/publish/get-started)、[StoreContext 包更新](https://learn.microsoft.com/zh-cn/windows/apps/package-and-deploy/package-updates-from-store)、[F-Droid 收录政策](https://f-droid.org/docs/Inclusion_Policy/)、[F-Droid 可重复构建](https://f-droid.org/docs/Reproducible_Builds/)、[F-Droid 开发者 FAQ](https://f-droid.org/docs/FAQ_-_App_Developers/)。

---

## 0. 结论先行

| 问题 | 结论 |
| --- | --- |
| Windows 商店版要不要单独维护 | 要。作为每次发版的第三条产物，但不能简单复用现有 exe 的行为。 |
| Android FD 版要不要单独维护 | 要。但按 F-Droid 机制，**正确的做法是提供可重复构建的源码配方，而不是我们自己的 FD 签名 APK**。 |
| 商店版能否从 Gitee/GitHub 下载 EXE | 不能。要彻底移除该分支，不能只改成「先问一句」。 |
| 商店版要不要跳转到 Microsoft Store | 要。唯一更新入口统一为商店产品页/商店应用内更新。 |
| **MSIX 要不要传 Release 附件** | **不传。** 见第 4 节。 |
| **FD 版 APK 要不要传 Release 附件** | **不传。** 见第 4 节。 |

---

## 1. Windows 商店版（MSIX）

### 1.1 涉及的模块与文件

| 层 | 文件 | 现状 | 需要的改造 |
| --- | --- | --- | --- |
| 常量 | `pdfmask.py:92-96` | `GITEE_URL` / `RELEASES_URL` / `UPDATE_ASSET_SUFFIX=".exe"` | 新增商店标识与商店产品页 URL 常量；不改原有常量，普通版行为保持不变 |
| 更新封装 | `pdfmask.py:3330 check_update()` | 直接转调 `_upd.check_update()` | 商店版走独立分支：只查参考版本，不返回可下载地址 |
| 更新引擎 | `pdfmask_update.py`（513 行级规模） | 双通道查 releases、白名单校验、返回 `url`/`urls`/`asset` | 商店版**不调用**；不要让它的下载分支进入商店包执行路径 |
| HTTP 接口 | `pdfmask.py:4125`、`:4352` `/api/check_update` | 返回完整结果含下载地址 | 商店版返回的字典里 `url`/`urls`/`asset` 必须为空，新增 `storeUrl` 字段 |
| 前端更新卡片 | `pdfmask_webui.py:2190-2230` `checkBtn` / `updOpen` / `updCopy` | 有更新就 `openUpdateUrl(r.url)` 自动开浏览器下载 | 商店版改为「仅展示参考版本 + 前往 Microsoft Store 按钮」 |
| 启动自动检查 | `pdfmask_webui.py:2436-2460 autoCheckUpdates()` | 有更新自动跳浏览器 | 商店版禁用自动跳转；最好整段不执行 |
| 更新说明弹窗 | `pdfmask_webui.py:2279-2435` | 含「立即更新」「继续用旧版」等动作 | 商店版去掉安装/下载动作，只留说明与商店入口 |
| 版本展示位 | `pdfmask_webui.py:598`、`:846`、`fillDigest()` | 显示当前版本、更新说明里的 Release 链接 | 商店版版本行加「商店版」标识；Release 链接换成商店链接 |
| 设置项 | `pdfmask_webui.py:1605-1620` 更新源/自动检查分段控件 | 可选 Gitee/GitHub、自动/手动 | 商店版隐藏这两个分段控件（选了也不生效） |
| 打包 | `dev/msix/build_msix.py`、`AppxManifest.template.xml`、`store-identity.json` | 载荷是原 exe | 增加一个「商店版构建开关」，保证产出的是改造后的 exe；清单里 `Identity.Publisher` 必须与 Partner Center 完全一致 |

### 1.2 行为边界（推荐口径）

**允许的：**
- 启动时静默检查一次**参考版本号**，来源可以是 Gitee/GitHub 的公开 releases 元数据，但**优先级应为对应商店**；商店未返回或不可达时才退回公开仓库，且只取版本号字符串。
- 界面显示「当前版本 vX / 商店参考版本 vY」这类中性文字，附带更新说明摘要。
- 唯一的跳转入口：`ms-windows-store://pdp/?ProductId=<产品ID>` 或 Partner Center 给出的商店产品页 HTTPS 地址。

**禁止的：**
- 不下载 EXE、不打开 EXE 直链、不出现「立即更新」「自动下载」「覆盖安装」按钮。
- 不把 `url` / `urls` / `asset` 传给前端；前端也不得从 `releasesUrl` 推导下载入口。
- 不以任何形式触发_self-update_（本项目的 exe 实际是「跳浏览器下载」，并无进程内自替换，但商店版应把这条路径整体拿掉）。

**技术实现要点：**
- 识别商店版用**构建开关**，不要靠运行时猜路径。推荐由打包脚本在MSIX载荷里放一个标记文件（如 `store-build.flag`），Python 启动时读它；或构建时用独立 spec 注入常量。运行时检查 `C:\Program Files\WindowsApps` 只是兜底，不能作为唯一依据。
- 商店版与普通版共用 `VERSION`，但**商店包版本走 `X.Y.(Z*100+R).0` 映射**（见 `docs/08`），两者数字不同是正常的，不要试图统一。
- 商店版的配置目录 `%APPDATA%\PDF隐私打码工具` 在 MSIX 容器里会被重定向，这是商店版的预期行为，不是 bug。

### 1.3 官方依据要点

- 微软明确 MSIX 商店提交「免费自动签名、商店托管更新、差量下载」；**商店版不需要自带 updater**。
- 若要做应用内更新，官方提供 `Windows.Services.Store.StoreContext`（`GetAppAndOptionalStorePackageUpdatesAsync` / `RequestDownloadAndInstallStorePackageUpdatesAsync`），需要包标识，适用于商店分发的 MSIX。本项目是 Python + PyInstaller，走 WinRT 集成成本高；按你的要求「只提示、跳商店」是更稳妥的最小实现。
- 商店自动更新在应用关闭后进行；应用开着时用户可能看不到更新，这是商店机制本身的行为，靠跳商店页提示即可，不要自建下载通道。

---

## 2. Android F-Droid 版（FD）

### 2.1 涉及的模块与文件

| 层 | 文件 | 现状 | 需要的改造 |
| --- | --- | --- | --- |
| 构建配置 | `android/app/build.gradle.kts` | 单一 `applicationId = "com.neurotracee.pdfmask"`；`versionCode` 由四段版本算出 | 新增 product flavor（如 `fdroid`）或独立 applicationId 后缀 `.fd`；独立签名配置；版本名加 `-fd` 标识 |
| 签名 | `android/keystore.properties`、`signingConfigs.release` | 一套 release 签名 | **FD 版用独立 keystore**，且私钥不进仓库；签名指纹单独记录用于核验 |
| 更新偏好 | `AppPrefs.kt:42,46,89-91,121-134` | `autoCheck=true`、`updateSource=auto/gitee/github` | FD 版默认 `autoCheck=false`；隐藏或移除 updateSource 控件 |
| 启动检查 | `ui/AutoUpdate.kt:79-102` | `LaunchedEffect` 调 `Updater.check()` | FD 版整段不执行；或用编译开关 (`BuildConfig.IS_FDROID`) 早退 |
| 更新引擎 | `Updater.kt`（513 行） | 查 Gitee/GitHub releases、白名单、返回下载 URL | FD 版不调用；不从仓库元数据构造下载链接 |
| 下载与安装 | `UpdateApk.kt`（354 行）：`fetch()`、`install()`、`PackageInstaller`/installer intent | 下载 APK 并拉起安装 | FD 版不编入或不可达；移除 `REQUEST_INSTALL_PACKAGES` 权限 |
| 权限声明 | `AndroidManifest.xml:19` `REQUEST_INSTALL_PACKAGES` | 为更新安装而生 | FD 版 manifest 去掉；同时保留 `INTERNET` 仅当其他功能需要（本项目主要本地运行，需评估） |
| 更新 UI | `ui/UpdateAction.kt`、`ui/UpdateNotes.kt`、`ui/AppInfoDialog.kt`、`ui/SettingsDialog.kt` | 「检查更新 / 下载 / 安装」入口 | FD 版只保留「去 F-Droid 查看」；移除下载与覆盖安装按钮 |
| Release 摘要 | `ReleaseDigest.kt` | 从 releases body 解析更新说明 | FD 版可用于展示参考说明，但不得携带下载地址 |
| 更新入口 URL | `Updater.kt:34-35` `RELEASES_PAGE` / `GITEE_PAGE` | GitHub/Gitee releases | 换成 F-Droid 应用页（如 `https://f-droid.org/packages/<applicationId>/`） |
| 清单元数据 | 新增 `fastlane/metadata/android/...`、`changelogs/<versionCode>.txt` | 无 | F-Droid 收录需要；从 tagged commit 读取 |

### 2.2 行为边界（推荐口径）

**允许的：**
- 统一命名与标识：显示名带 `FD`，`applicationId` 用 `<base>.fd`（例如 `com.neurotracee.pdfmask.fd`），`versionName` 后缀 `-fd`。
- 独立签名密钥，与普通版彻底分开。
- 版本信息可展示为「参考版本」，来源以 F-Droid 仓库元数据优先；F-Droid 不可达时可退回公开仓库只读版本号，但**不显示、不提供APK 下载**。
- 更新入口只跳 F-Droid 应用页，由 F-Droid 客户端负责下载安装。

**禁止的：**
- 不自动检查外部更新（`autoCheck` 恒为 false）。
- 不下载 APK、不拉起安装器、不覆盖安装。
- 不声明 `REQUEST_INSTALL_PACKAGES`。
- 不做「静默切换渠道」——两个版本签名不同，Android 不允许互相覆盖安装，必须是卸载后重装；界面要如实说明。

### 2.3 官方依据里一个必须澄清的点

F-Droid 官方 FAQ 说明：**非可重复构建的应用由 F-Droid 用自己的密钥签名，每个应用一把新钥匙**；Android 要求签名一致才能原地升级，所以 F-Droid 版与开发者自签名版**无法互相覆盖**。官方同时鼓励做可重复构建，验证通过后 F-Droid 可以发布开发者的签名 APK。

因此有两条例外的、也更「正统」的路线：

- **路线 A（推荐起步）：** 我们提供干净的源码 + fdroiddata 配方，由 F-Droid 服务器构建并用 F-Droid 密钥签名。此时 FD 版的签名是 F-Droid 的，不是我们的；我们仓库里的 `.fd` 包名要写进配方，`applicationId` 一旦发布就不能改。
- **路线 B（进阶）：** 做到可重复构建后，用我们自己的 FD 签名 APK 作为「参考二进制」，通过 `Binaries:` 指令让 F-Droid 验证并发布我们签名的 APK。这样更新来自 F-Droid 但签名是我们的，仍可与我们自分发的 FD 版互升。

无论哪条路线，**FD 版都不该从 Gitee/GitHub 下载 APK**——那正是 F-Droid 收录政策要避免的 anti-feature（应用自行从外部渠道获取代码）。

> 注意：如果走路线 A，F-Droid 会用它的密钥对同一个 `applicationId` 签名，与我们自签的 FD APK 冲突。所以在决定「FD 版用独立签名」之前，必须先决定走 A 还是 B；否则会出现两份都为 FD、但互不兼容的 APK。这是本次改造最大的决策分叉点。

---

## 3. 两端共用的约束

- **版本号三处对齐仍然成立**：`pdfmask.py` 的 `VERSION`、`android/app/build.gradle.kts` 的 `appVersionName`、`version_info.txt` 的 `filevers`/`FileVersion`。FD 版加 `-fd` 后缀属于**展示层**，不要改动 `appVersionName` 本体和 `versionCode` 算法，否则破坏对齐。
- **隐私零容忍**：商店描述、FD 元数据、更新说明、Release 正文、截图一律不得出现真实姓名/证件号/手机号/住址，统一用脱敏写法。
- **Release 基线铁律**：写更新说明时基线是上一个**已公开发布**版本，不写「某端补齐某端已有功能」这类暗示。
- **同步三处**：任何源码改动都要重新打 exe / MSIX、同步 M 盘副本、重建 APK（含 FD flavor）。商店版和 FD 版是**增量产物**，不是替代原渠道。

---

## 4. 是否作为 Release 附件上传：分析与推荐

### 4.1 Windows MSIX —— 不传

**理由：**

1. **身份不匹配，传上去也没人能装。** MSIX 包里的 `Identity.Name` / `Publisher` 必须与 Partner Center 产品标识逐字符一致。这意味着 Release 附件里的包只能装到某一个账号名下；别人下载后无法安装，或装的是「冒名」包。
2. **签名会被商店替换。** 商店认证后用自己的证书重签，Release 附件里的自签名版本与用户从商店拿到的版本字节不同，留着只会制造「哪个是真的」的混乱。
3. **更新机制冲突。** 商店版更新由商店托管。Release 上挂一个静态 MSIX，用户装了之后既不会收到商店更新，又会绕过商店的差量与强制更新策略。
4. **体积与可达性。** 单个 MSIX 约 73 MB，每次发版都要传一份；对国内用户还多一条下载不动的链路，而商店本身已经解决了分发。
5. **认证风险。** 公开仓库里同时存在「商店版安装包」和「告诉用户去商店下载」两种口径，容易被误读为绕过商店分发。

**替代做法：** Release 正文写清「Windows 商店版请到 Microsoft Store 搜索 XXX」，附商店产品页链接；构建脚本与文档留在仓库，谁想自己打都可以按文档复现。

### 4.2 Android FD 版 APK —— 不传

**理由：**

1. **F-Droid 的设计就是不信上游二进制。** 官方从源码重建并（在路线 A 下）用自己的密钥签名。我们把 FD APK 挂到 Release，与 F-Droid 的分发模型重复且相互矛盾。
2. **签名会冲突。** 路线 A 下 F-Droid 签名与我们自签的 FD APK 不同，两个都叫 FD、包名也一样，用户装哪个都可能更新失败。
3. **`/releases/latest` 只能有一个主 APK。** 现在 Release 挂着普通版 APK，自动更新器、Obtainium 之类工具都取第一个 `.apk`。再加一个 FD APK，轻则弹「选哪个」，重则推错包。已有同类项目的记录明确指出：一版多 APK 需要额外 `apkFilterRegEx` 才能让工具选对。
4. **`fdroiddata` 有专门通道。** 需要参考二进制时，走 `Binaries:` 指令指向单独命名的产物/标签，由 F-Droid 验证后发布；这与 GitHub 的「最新 Release」是两回事，不应混为一谈。
5. **二维码/文档里挂错链接的代价高。** 用户扫到 FD APK 装不上，客服成本远大于收益。

**替代做法：**
- 路线 A：Release 只提供普通版 APK；仓库里提供 `fdroiddata` 配方草稿与 F-Droid 应用页链接。
- 路线 B：若确实做到可重复构建，把 FD 参考 APK 放在**独立命名的预发布标签**（如 `fd-v1.4.11.5`）供 `Binaries:` 指向，并明确标注「仅用于 F-Droid 构建校验，不要手动安装」。这不是常规 Release 附件。

### 4.3 一张表看懂

| 产物 | 上传商店/GitHub | 上传 Gitee/GitHub Release | 更新来源 | 签名 |
| --- | --- | --- | --- | --- |
| Windows 普通版 exe | 否 | 是（现状） | Gitee/GitHub | PyInstaller，无 Authenticode |
| Windows 商店版 MSIX | 是（Partner Center） | **否** | Microsoft Store | 商店重签 |
| Android 普通版 APK | 否 | 是（现状） | Gitee/GitHub | 现有 release keystore |
| Android FD 版 APK | 由 F-Droid 仓库分发 | **否**（路线 B 的参考 APK 走独立预发布） | F-Droid | F-Droid 密钥（A）或独立 FD 密钥（B） |

---

## 5. 实施顺序建议

1. **先定路线**：Android 走 A 还是 B（这是签名与包名的前置决策）。
2. **Windows 改造**：加商店构建开关 → 改更新封装与前端 → 重打 exe → 重新生成 MSIX → 本机侧载验证 → 提交商店。
3. **Android 改造**：加 flavor 与独立签名 → 关掉更新引擎/安装器/权限 → 改入口 URL → 重建 APK → 只安装不启动（按你的设备授权规则）→ 准备 fdroiddata 配方。
4. **文档同步**：更新 `docs/08`、README、官网下载区，把三个/四个渠道说清楚。
5. **Release 正文**：只写普通版附件 + 商店/F-Droid 入口链接，不放特殊版附件。

---

## 6. 已选路线 A 的实施记录（2026-12-10）

用户已明确选择 **路线 A**：FD 版由 F-Droid 从源码构建并用 F-Droid 密钥签名。本仓库不生成、不保存我们自己的 FD 密钥；普通版签名配置完全不变。

| 项目 | 实施结果 |
| --- | --- |
| 构建 flavor | 新增 `regular` 与 `fd` 两个 product flavor，维度 `store`；命令为 `gradle assembleRegularRelease` / `gradle assembleFdRelease` |
| 包名 | 普通版 `com.neurotracee.pdfmask`；FD 版 `com.neurotracee.pdfmask.fd`（`applicationId` 一旦上架不可再改） |
| 标识 | FD 版应用名加 `FD`，`versionName` 带 `-fd` 后缀；`appVersionName` 本体仍为四段产品版本，三处版本号对齐不受影响 |
| 签名 | 签名从 `buildTypes.release` 移到 `regular` flavor；FD flavor 不配置签名，产出 `app-fd-release-unsigned.apk`，由 F-Droid 重签；**路线 B 所需的自有 FD keystore 不存在** |
| 权限 | FD flavor 清单合并时删除 `INTERNET` 与 `REQUEST_INSTALL_PACKAGES`；FileProvider authority 改为 `${applicationId}.updatefile`，两个 flavor 可共存 |
| 自动更新 | `AppPrefs.autoCheck` 在 FD 版强制为 false；`App.kt` 不调用 `AutoUpdateGate()`；`AutoUpdateGate` 内部再加 `IS_FDROID` 早退 |
| 下载与覆盖安装 | `UpdateActionBlock` 在 FD 版只显示 F-Droid 提示，不调用 `UpdateApk.fetchAndInstall()` / `retryInstall()`，也不拉起系统安装器 |
| 设置与关于 | 设置里的检查方式、更新源、检查按钮在 FD 版整体不显示，只保留版本信息与「在 F-Droid 中查看」；关于页与首页提示同步改为 F-Droid 托管口径 |
| 更新入口 URL | `BuildConfig.FD_URL = https://f-droid.org/packages/com.neurotracee.pdfmask.fd/`；不再出现 Gitee/GitHub 的 APK 下载地址 |
| Release 附件 | 维持本文件结论：FD APK 不上传到 Gitee/GitHub Release；F-Droid 侧由 `fdroiddata` 配方从源码构建 |

**仍然需要在仓库外完成**：在 `fdroiddata` 中提交该应用的配方（Build 段指向本仓库 tagged commit、指定 `appid = com.neurotracee.pdfmask.fd`、gradle 任务 `assembleFdRelease`、输出 `app/build/outputs/apk/fd/release/app-fd-release-unsigned.apk`），以及 F-Droid 客户端可见的应用元数据。这些属于 F-Droid 仓库，不放进本项目 Release。

---

## 7. 最终取舍（2026-12-10 用户决定）

- **Android FD 版：放弃上架 F-Droid。** 理由：用户稀少，对本项目的曝光与宣传价值不高。已完成的路线 A 代码**原样保留、不回滚、不提交 fdroiddata 配方**；普通版 `regular` flavor 与现有分发链路完全不受影响。若以后改变主意，可直接从第 6 节的产物与配方说明接着做，无需重做改造。
- **Windows 商店版：继续推进。** MSIX 打包链路保持就绪，下一步只等账号本人在 Partner Center 预留名称并提供 Product identity 三项真实值，随后换掉占位身份重新打包、上传认证。具体待办见 `docs/08-微软商店MSIX提交.md` 第 6 节。
- 两版都**不上传 Gitee/GitHub Release 附件**，第 4 节结论不变。

---

## 8. Windows 商店版更新入口改造（2026-12-11 已实施）

按第 1 节方案落地，用户口径：**商店特供版不更新、不自动覆盖更新、也不自动下载**；「更新」只弹一个参考说明，引导去微软商店；用户可自行点开 Release 页看，但程序绝不代下载。普通版（官网 exe）行为完全不变。

### 8.1 识别机制

- `pdfmask.py` 新增 `IS_STORE_BUILD` / `STORE_URL`，启动时读 exe 同目录（或 `_MEIPASS`）的 `store-build.flag`；标记文件第一行是商店产品页地址。
- 普通 exe 没有这个文件，所有商店分支都不进入，行为与改造前逐字一致。
- `dev/msix/build_msix.py` 打包时写入该标记文件；商店产品页地址取自 `store-identity.json` 的 `storeUrl` 字段（当前留空，用微软商店搜索页兜底）。拿到真实 ProductId 后只改这个字段重打包，**不用改代码**。

### 8.2 后端行为

- `pdfmask_update.py` 新增 `reference_versions()`：只查 Gitee / GitHub 两通道最新版本号，**不返回 `url` / `urls` / `asset`**，界面拿不到任何可下载地址。
- `pdfmask.check_update()` 商店版走此函数，附加 `storeBuild` / `storeUrl` / `storeVersion`（`X.Y.(Z*100+R).0` 映射，如 `1.4.11.5 → 1.4.1105.0`）。
- `_settings_payload()` 同样带商店字段，前端据此切换口径。

### 8.3 前端行为（商店版）

- 「检查更新」卡片与启动检查弹窗都改为：并列显示 **当前商店版 / Gitee 最新 / GitHub 最新** 三个参考版本号 + 一段说明。
- 说明写明：这是微软商店特供版、更新由商店托管、程序不会自动下载或覆盖安装；若改从 Release 自行安装普通版，安装包未经商店签名，可能不再收到商店更新、需手动更新、两版保存目录不互通——是否更换由用户决定。
- 按钮只有三个，全是跳转、没有下载：
  1. **前往 Microsoft Store 更新（推荐）** → `storeUrl`；
  2. **去 Release 页面看看（不下载）** → Gitee / GitHub releases 页；
  3. **知道了 / 暂不更新** → 直接关闭。
- 关闭弹窗不再走普通版的「再看一眼」挽留（那条路径含「现在更新」引导下载）。
- 设置页隐藏「更新检查方式 / 更新源」两段控件；版本行标注「商店版」并显示映射后的商店版本号。

### 8.4 验证

- `py_compile` 三个 py 文件通过；前端 JS 抽取后经 Node `--check` 语法通过。
- 双模式集成测试：放标记文件时 `IS_STORE_BUILD=True`、`check_update()` 无下载字段、`storeVersion=1.4.1105.0`；移走标记后普通版仍返回 `url`/`urls`。
- WACK 认证：打包层可修项已清零，复测 22 PASS / 1 可选 FAIL（INDEX 88，PyInstaller 固有）/ 1 WARNING（INDEX 92，tkinter DPI），详见 `docs/08`。
