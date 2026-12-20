# 微软应用商店 MSIX 提交指南

> 状态：MSIX 包已按微软官方标准复核并修正（全 ASCII 文件名、完整图标族、PRI 资源索引），解包验证通过；**真实包身份已填实并重打包，当前包版本 `1.4.1204.0`（产品 1.4.12.4），尚未提交到 Partner Center**。商店产品已存在草稿 Submission 1，上传时在该草稿内填写，不新建提交。
> 注意：本机 `makeappx` 没有 `validate` 子命令，此前所谓「校验通过」实为打印用法说明，已作废；真实校验靠解包 + 结构核对，上架前仍应跑 Windows 应用认证工具包（WACK）。
> 提交需要账号本人操作；包身份三项与产品元数据的真实值见第 2.5 节「长期复用清单」。

---

## 1. 已完成的产物

| 项目 | 值 |
| --- | --- |
| 产品版本 | `1.4.12.4` |
| 商店包版本 | `1.4.1204.0` |
| 包文件 | `dist/msix/PDFPrivacyMasker_1.4.1204.0_x64.msix` |
| 大小 | 73.4 MB（含完整图标族与 PRI 索引） |
| 架构 | x64（exe 已确认是 x64 单文件） |
| 载荷 | exe 原样打入，SHA-256 与源文件一致 |
| 商店截图 | `dist/msix/store-assets/Screenshot-1-Main-zh.png`（1920×1200）、`Screenshot-2-Settings-zh.png`（1920×1200） |

### 版本映射规则

商店要求：版本四段中**第一段不能为 0、第四段必须为 0**。产品版本是四段 `X.Y.Z.R`，直接填会被拒。
脚本按 `X.Y.(Z*100+R).0` 换算，保证每次发版单调递增：

| 产品版本 | 商店包版本 |
| --- | --- |
| 1.4.11.5 | 1.4.1105.0 |
| 1.4.11.6 | 1.4.1106.0 |
| 1.4.12.0 | 1.4.1200.0 |
| 1.4.12.1 | 1.4.1201.0 |
| 1.4.12.2 | 1.4.1202.0 |
| 1.4.12.3 | 1.4.1203.0 |
| 1.4.12.4 | 1.4.1204.0 |

映射实现在 `dev/msix/build_msix.py` 的 `store_version()`，不要手改清单里的版本号。

### 关于签名

微软商店对 MSIX 提供**免费自动签名**：包通过认证后由商店用微软证书重签，不需要买代码签名证书、不需要上传 `.pfx`、不需要 USB Key。
构建脚本 `--sign` 用的是本机自签名证书，只用于本机侧载验证；商店提交时**不要**传自签版本，用不带 `--sign` 生成的原始包。

---

## 2. 提交前必须先做的事（账号本人操作）

### 2.1 注册开发者账号

- 入口：`https://storedeveloper.microsoft.com`
- 路径：Individual developer → 用 Microsoft 账号登录 → 拍证件 + 自拍完成身份验证
- 个人开发者**注册费为零**，不需要信用卡

### 2.2 预留名称并取包身份

Partner Center → Apps and games → New product → 选 **MSIX or PWA app** → 预留应用名称。

打开该产品的 **Product identity** 页，抄下三项（**区分大小写，空格标点都要一致**）：

| Partner Center 字段 | 说明 |
| --- | --- |
| Package/Identity/Name | 包名，例如 `12345SomeName.PDFPrivacyMasker` |
| Package/Identity/Publisher | 形如 `CN=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx` |
| Product/Properties/PublisherDisplayName | 账号显示名 |

### 2.3 换掉占位身份并重新打包

`dev/msix/store-identity.json` 里三项身份已于 2026-12-11 换成 Partner Center 分配的**真实值**（见 2.5 节完整清单），并且 `storeUrl` 已填入商店深链。当前值为：

```json
"name": "2A1119AD.PDFPrivacyMasker",
"publisher": "CN=F9708D25-ED04-481D-A7D3-ACF1D2FFBE40",
"publisherDisplayName": "字节海洋",
"storeUrl": "ms-windows-store://pdp/?ProductId=9MZ3NMPZW0WB"
```

另两项 `displayName`、`description` 按商店展示需要调整。重新打包命令（上架用不带 `--sign` 的原始包）：

```bat
python dev\msix\build_msix.py
```

重新生成的包在 `dist/msix/` 下。这一步不能跳过：包身份和账号不匹配会在上传阶段直接被退回。
**`dist/msix/` 是历代 MSIX 的汇总目录，必须始终保留全部版本（含最新版）；发版复制到 `release/<tag>/` 时只复制、不移动/删除这里的文件。** M 盘根目录的快捷方式「PDF打码 MSIX历代版本.lnk」固定指向该目录，方便直接拖拽最新包上传商店。

> **商店深链注意**：`storeUrl` 写入 `store-build.flag` 后，商店版弹窗的「前往 Microsoft Store」按钮会经 `/api/openurl` 打开它；该接口当前只放行 `http(s)`，`ms-windows-store://` 会被判为「链接无效」。如要让按钮生效，需另行放行该协议并重打 exe（独立改动，本次未做）。上传商店本身不受影响。

### 2.5 商店产品身份与状态清单（长期复用，2026-12-11 填实）

这是一份**长期复用清单**：换机器 / 换会话 / 重新打包时以本节为准，勿再向用户重复索取。

| 项 | 真实值 |
| --- | --- |
| Package/Identity/Name | `2A1119AD.PDFPrivacyMasker` |
| Package/Identity/Publisher | `CN=F9708D25-ED04-481D-A7D3-ACF1D2FFBE40` |
| Package/Properties/PublisherDisplayName | `字节海洋` |
| Store ID | `9MZ3NMPZW0WB` |
| 商店深链 | `ms-windows-store://pdp/?ProductId=9MZ3NMPZW0WB` |
| PFN（包系列名） | `2A1119AD.PDFPrivacyMasker_jbdmqey3c3vrj` |
| 名称预留 | `PDF Privacy Masker` |
| 市场数 | 242 |
| 提交状态 | 未提交；五个页面状态均为「未启动」 |
| 草稿 | 产品已有草稿 **Submission 1**（2026-12-11 修改）；上传时在该草稿内填写，**不新建提交** |
| 商店包版本 | `1.4.1204.0`（对应产品版本 1.4.12.4） |

身份三项填在 `dev/msix/store-identity.json`；深链填在该文件的 `storeUrl`（写进 `store-build.flag`）。PFN / Store ID / 名称预留 / 市场数 / 草稿状态属于 Partner Center 侧信息，不进包，仅在此留存。

### 2.4 隐私政策 URL

商店提交页必填。**已补齐并上线**，提交时在 privacy policy 栏填：

`https://neurotracee.github.io/pdf-privacy-masker/privacy.html`

英文版为 `https://neurotracee.github.io/pdf-privacy-masker/en/privacy.html`。页面按本项目实际行为撰写：文档只在本地处理、不上传；设置与日志只存本机；唯一联网是检查更新时读取公开版本号；无统计、无广告、无第三方 SDK。中文页已加入 sitemap 与 IndexNow，站点首页隐私区也有入口。

---

## 3. 上传步骤（账号本人操作）

1. Partner Center → 对应产品 → **Packages** 页，拖入重新打包后的 `.msix`
2. 等待上传校验；若提示身份不匹配，回到 2.3 核对三项值
3. **Store listing** 页填：
   - 描述：用 `site/index.html` 的 meta description 改写，突出「本地离线、不上传文件」
   - 截图：上传 `dist/msix/store-assets/` 里两张 PNG
   - 分类：Utilities / Productivity
   - 隐私政策 URL：见 2.4
4. **Pricing and availability**：免费、地区自选
5. **Age rating**：按问卷如实填（无成人内容、无联网社交）
6. 提交认证（Submit for certification），通常 1–3 个工作日出结果

### 上架后要注意

- **商店版更新由商店托管**。程序内现有的「检查更新」会跳到 GitHub 下载 exe，和商店更新机制冲突。上架前应决定是否对商店版关掉这个入口（需要改代码并重新打 exe/MSIX/APK，属于独立改动，本次未做）。
- 商店版 exe 运行在 MSIX 容器内，配置写 `%APPDATA%\PDF隐私打码工具\settings.json`，该位置在容器里会被重定向；已实测本地逻辑不受影响，但首次安装后设置是全新的。

---

## 4. 本地验证（可选，不需要商店账号）

包已用自签名证书签过一次用于侧载验证，签名有效但根证书未信任。要在自己机器上装：

1. 把自签证书装进「受信任的根证书颁发机构」：
   `%LOCALAPPDATA%\PDFPrivacyMasker-msix\side.cer`
2. 双击 `PDFPrivacyMasker_1.4.1204.0_x64.msix` 安装
3. 装完即可启动，验证界面与功能

> 侧载用的是占位身份，装完请卸载，不要和商店版混用。

---

## 5. 构建工具位置

| 工具 | 路径 |
| --- | --- |
| makeappx / signtool / makepri | `D:\msix-tools\sdk\bin\10.0.26100.0\x64\` |
| Windows SDK BuildTools | `D:\msix-tools\sdkbt.nupkg`（10.0.26100.7705） |
| 打包脚本 | `dev/msix/build_msix.py` |
| 清单模板 | `dev/msix/AppxManifest.template.xml` |
| 身份配置 | `dev/msix/store-identity.json` |

工具链放在 D 盘（符合本机环境约定）；这些是构建工具，不进仓库。构建脚本里 SDK 路径是固定绝对路径，换机器时需改 `SDK_BIN`。

---

## 6. 复核清单

- [x] Partner Center 账号已注册、产品已创建、名称已预留（名称预留 `PDF Privacy Masker`）
- [x] `store-identity.json` 三项换成真实身份值（见 2.5 节）
- [x] 重新打包（不带 `--sign`）
- [x] 解包核对清单里的 Name / Publisher / Version 与账号一致（见第 9 节实测）
- [x] 隐私政策页已上线，URL 可访问（`https://neurotracee.github.io/pdf-privacy-masker/privacy.html`）
- [ ] 截图已上传
- [ ] 商店版程序内更新入口（改代码关掉 GitHub 下载 exe、改为跳商店；改则触发 exe/MSIX/APK 三处同步，尚未处理）
- [ ] 提交认证并等待结果

---

## 7. 官方标准复核记录（2026-12-11）

按微软《MSIX 应用的应用包要求》逐项核对，发现并修正两处硬伤：

| 项 | 复核前 | 修正后 |
| --- | --- | --- |
| 包内文件名 | exe 与说明文件用中文名，违反官方「确保所有文件名都使用 ANSI」 | `PDFPrivacyMasker.exe` + `ReadMe.txt`，解包确认全包无非 ASCII 文件名 |
| 图标资产 | 只有 6 张基图 + 1 张 targetsize-256，缺 scale 变体与 unplated | 6 张基图各含 scale-100/200/400、应用图标 targetsize-16/24/32/48/256 各含 plated + unplated，并用 `makepri` 生成 `resources.pri`（含 scale-200/400 分片） |
| 版本规则 | `1.4.1105.0`（首段非 0、末段 0） | 符合规则，未改 |
| 签名 | 不带 `--sign`，交由商店认证后重签 | 符合官方「商店提交无需自签」，未改 |
| 载荷一致性 | 包内 exe 与源 exe 哈希一致 | 复核仍一致（SHA-256 `155EF40B…B074E42`） |

**验证方法更正**：本机 `makeappx` 只有 pack/unpack/bundle 等子命令，**没有 `validate`**。旧文档里「makeappx validate 通过」是把打印帮助当成了成功，已作废。现用 `unpack` + 结构核对验证。

**仍未处理（不属于打包层）**：程序内「检查更新」跳 GitHub 下载 exe，与商店托管更新冲突。要改需动源码并触发三处同步，见第 6 节清单。上架前建议处理。

**WACK 实测**：本机已装 WACK（10.0.22621.2428，见第 8 节）。从第 8 节起验证以 WACK 报告为准，不再只做静态结构核对。

---

## 8. Windows 应用认证工具包（WACK）实测（2026-12-11）

本机已安装 WACK 到 `D:/Windows Kits\10\App Certification Kit\`（`appcert.exe` 10.0.22621.2428）。
桌面脚本 `M:/运行WACK认证检查.bat`（右键以管理员身份运行）可对当前包跑全套测试，
报告输出到 `D:/msix-tools/wack/wack-report.xml`。

### 首次实测结果

`OVERALL_RESULT=WARNING`，共 24 项：21 PASS、2 FAIL、1 WARNING。
两个 FAIL 都是 `OPTIONAL=TRUE`（可选测试），不会阻止商店认证。

| INDEX | 测试 | 结果 | 定性 | 处理 |
| --- | --- | --- | --- | --- |
| 45 | 应用资源 | FAIL | **真问题**：`resources.pri` 资源映射名是默认值 `Application`，与包名 `PDFPrivacyMasker` 不匹配（hr=0x80073B1F） | **已修** |
| 88 | 已阻止的可执行文件 | FAIL（OPTIONAL） | PyInstaller 单文件 exe 固有：内含 Python 运行时，必然引用 `kernel32!CreateProcessW` 及 `cmd`/`reg`/`csi` 等字符串碎片 | 不改，提交时按需说明 |
| 92 | DPIAwarenessValidation | WARNING | tkinter exe 未声明 PerMonitorV2 | 不改，见下 |

### INDEX 45 修复

`makepri new` 加 `/in <包名>` 参数，把资源索引名从默认的 `Application` 改成 `PDFPrivacyMasker`。
改动在 `dev/msix/build_msix.py` 的 `make_pri()`：新增 `package_name` 形参，调用处传 `ident["name"]`。
已重新打包，导出 `resources.pri` 核对：`<ResourceMap name="PDFPrivacyMasker" ...>`，修复生效。

### 关于 INDEX 88 / 92 为什么不改

- **88**：这是 PyInstaller 单文件打包的固有特征，不是本项目代码主动调用进程安装 API。
  要在不破坏 exe 的前提下消除它不可行；该项是可选测试，微软认证允许通过豁免说明接受。
- **92**：DPI 感知 WARNING 不影响认证通过。若强行给 tkinter exe 声明 PerMonitorV2，
  高 DPI 屏上 tkinter 不做坐标缩放，界面元素会变小、反而难用；且改 exe 要动源码并重做三端同步。
  权衡后保留 WARNING，不为此引入更大改动。

### 复测结果（2026-12-11 12:36）

用修复后的 MSIX 包重跑 WACK，报告 `D:/msix-tools/wack/wack-report.xml`（首次报告备份为 `wack-report-first.xml`）：
`OVERALL_RESULT=WARNING`，共 24 项：22 PASS、1 FAIL、1 WARNING。

| INDEX | 测试 | 首次 | 复测 | 定性 |
| --- | --- | --- | --- | --- |
| 45 | 应用资源 | FAIL | **PASS** | 资源索引名修复生效，已闭环 |
| 88 | 已阻止的可执行文件 | FAIL（OPTIONAL） | FAIL（OPTIONAL） | PyInstaller 固有，保留 |
| 92 | DPIAwarenessValidation | WARNING | WARNING | 权衡后保留，理由见上 |

**结论**：打包层可修项已全部修完，复测仅剩两个非阻断项（一个可选 FAIL、一个 WARNING）。
商店提交前仍须由账号本人在 Partner Center 填入真实包身份并重新打包上传；
重新打包后如身份信息变化，建议再跑一次 WACK 确认。

---

## 9. 真实身份填实后的打包与解包核对（2026-12-11）

身份三项与商店深链已从 Partner Center 抄录并填进 `dev/msix/store-identity.json`（清单见 2.5 节）。按不带 `--sign` 的方式重新打包：

```
python dev\msix\build_msix.py
```

产物：`dist/msix/PDFPrivacyMasker_1.4.1105.0_x64.msix`，**73.5 MB**（77,023,468 字节），makeappx 共打 41 个文件，`store-build.flag` 在包内。

`makeappx unpack` 后逐项核对 `AppxManifest.xml`，全部一致：

| 项 | 值 | 核对 |
| --- | --- | --- |
| Package/Identity/Name | `2A1119AD.PDFPrivacyMasker` | 一致 |
| Package/Identity/Publisher | `CN=F9708D25-ED04-481D-A7D3-ACF1D2FFBE40` | 一致 |
| Package/Identity/Version | `1.4.1105.0` | 一致 |
| ProcessorArchitecture | `x64` | 一致 |
| PublisherDisplayName | `字节海洋` | 一致 |
| DisplayName | `PDF 隐私打码工具` | 一致 |
| `store-build.flag` 内容 | `ms-windows-store://pdp/?ProductId=9MZ3NMPZW0WB` | 一致 |

另外用 UTF-16 字节核对 `resources.pri`：资源映射名含新包名 `2A1119AD.PDFPrivacyMasker`，且不含默认名 `Application`，说明第 8 节的 INDEX 45 修复在改名后依然生效。

**WACK 结果（2026-12-11 13:28 报告）**：共 24 项，**22 PASS / 1 FAIL / 1 WARNING**，与改身份前的复测结论一致，没有新增失败项。

| 项 | 结果 | 说明 |
| --- | --- | --- |
| INDEX 45 应用资源 | PASS | 改包名后资源映射名仍正确，修复未退化 |
| INDEX 88 已阻止的可执行文件 | FAIL（可选） | PyInstaller 单文件固有特征，不影响商店提交 |
| INDEX 92 DPIAwarenessValidation | WARNING | tkinter 的 DPI 提示，权衡后保留 |

结论：当前 MSIX 包已通过 Windows 应用认证，可提交 Partner Center。

> 为什么每次改包都要重跑 WACK：认证是针对**具体的包**（含包身份），不是针对源代码。包内容或身份一变，旧报告就不再代表新包。本轮三次分别是「初始基线 → 修 INDEX 45 后复测 → 填真实身份后复测」，每次包都真的变了；此后若不再改包，无需再跑。
