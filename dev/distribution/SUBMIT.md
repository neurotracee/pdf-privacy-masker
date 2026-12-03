# 自然流量层：上架与收录操作指引

> 目标：让人**主动搜软件**的时候能找到它，而不是靠你天天发内容。
> 本目录里的清单已经生成并校验通过，剩下的动作按「谁能做」分成三类。

---

## 状态总览

| 平台 | 作用 | 我做到哪一步 | 还需你做什么 |
|---|---|---|---|
| **winget**（Windows） | 用户敲 `winget install` 就能装 | 清单已生成，`winget validate` **通过、无警告** | 二选一：一条命令自动提交 / 网页手工提交 |
| **Scoop**（Windows） | 技术用户装命令行工具的地方 | 清单已生成 | 建一个自己的 bucket 仓库（10 分钟，一次搞定） |
| **F-Droid**（Android） | 只收开源应用的商店 | RFP 正文已写好，并已写明 ONNX 预编译问题 | 用 GitLab 账号发一个 issue |
| **酷安**（Android） | 国内安卓用户找工具的主力 | 上架文案、截图清单已写好 | 实名账号提交，等审核 |
| **AlternativeTo**（海外） | 别人搜「XX 替代品」时找到你 | 英文条目、要勾选的替代品清单已写好 | 登录提交 |
| **awesome 列表** | GitHub 分类清单，顺带引流 | 候选列表见文末 | 逐个判断是否合适再提 PR |

> 我做不了的部分都卡在「需要第三方账号实名登录」这一步，不是技术问题。

---

## 一、winget（优先做，收益最大）

清单位置：`dev/distribution/winget/`
已通过官方校验：`winget validate --manifest dev/distribution/winget` → **清单验证成功**

收录后用户可以：
```
winget install Neurotracee.PDFPrivacyMasker
winget search pdfmask
```

### 方式 A：一条命令自动提交（推荐）

1. 下载 wingetcreate（微软官方工具，单文件 exe）：
   <https://github.com/microsoft/winget-create/releases/latest>
2. 把清单按这个目录结构放好（wingetcreate 要求）：
   ```
   manifests\n\Neurotracee\PDFPrivacyMasker\1.4.10.3\
       Neurotracee.PDFPrivacyMasker.yaml
       Neurotracee.PDFPrivacyMasker.installer.yaml
       Neurotracee.PDFPrivacyMasker.locale.zh-CN.yaml
       Neurotracee.PDFPrivacyMasker.locale.en-US.yaml
   ```
3. 在该目录的上一级执行：
   ```
   wingetcreate submit --token <你的GitHub Token> manifests\n\Neurotracee\PDFPrivacyMasker\1.4.10.3
   ```
   它会自动 fork `microsoft/winget-pkgs`、提交 PR，并返回 PR 链接。
4. 微软机器人会自动跑校验，一般 1–3 天合并。合并后所有 Windows 用户都能搜到。

> 注意：fork `winget-pkgs` 体积很大（数 GB），首次会比较慢，属正常现象。

### 方式 B：网页手工提交

清单内容只有几十行，也可以在 GitHub 网页上直接新建文件提交 PR。四个文件内容照抄 `dev/distribution/winget/` 里的即可。

---

## 二、Scoop（建自己的 bucket，最省事）

清单：`dev/distribution/scoop/pdf-privacy-masker.json`

**为什么建议自建 bucket 而不是提 PR 到 Extras**：Extras 审核要求严格（要求安装器规范、有时要求有官方安装包），自建 bucket 完全自主，用户一条命令就能装。

1. 在 GitHub 新建仓库，名字必须是 `scoop-bucket`
2. 里面建 `bucket/` 目录，把 `pdf-privacy-masker.json` 放进去
3. 用户这样装：
   ```
   scoop bucket add neurotracee https://github.com/neurotracee/scoop-bucket
   scoop install pdf-privacy-masker
   ```
4. 以后每次发版只改 `version`、`url`、`hash` 三个字段（`checkver` 会自动检测新版）

---

## 三、F-Droid（Android 开源商店）

正文：`dev/distribution/store-copy/fdroid-rfp.md`（已写好，直接复制）

1. 打开 <https://gitlab.com/fdroid/rfp/-/issues/new>
2. 标题：`com.neurotracee.pdfmask — Fully offline PDF redaction tool`
3. 正文粘贴文件内容，提交
4. 等 F-Droid 志愿者回复

**可能的结果**：
- 顺利：他们自己构建并收录
- 因为 `onnxruntime-android` 是预编译 `.so`，被要求走 `prebuilds` 白名单或提源码构建方案 —— 文件里已提前说明了这一点，减少来回

> 这一步周期最长（数周到数月），但一旦收录，是**唯一会给安卓端带长期自然流量**的地方。

---

## 四、酷安（Android 国内）

文案：`dev/distribution/store-copy/酷安上架文案.txt`

需要：实名认证的酷安账号 → 开发者中心 → 发布应用。
截图 4–6 张，**必须用假数据**（示例姓名/身份证号）。

审核要点已在文件末尾写明：避免「破解/去水印」类词汇，强调「开源、离线、无广告」。

---

## 五、AlternativeTo（海外搜索入口）

资料：`dev/distribution/store-copy/AlternativeTo提交资料.txt`

关键是**必须勾选 "alternative to"**（Adobe Acrobat Pro / PDF24 / Sejda / PDF Escape），否则用户搜替代品时不会出现你。

---

## 六、awesome 列表（可选，锦上添花）

候选，需逐个确认收录标准后再提 PR：

| 列表 | 是否适合 | 说明 |
|---|---|---|
| `pluja/awesome-privacy` | 可能适合 | 有「文档脱敏/文件清理」相关分类，需先看它当前分类结构 |
| `awesome-opensource-apps` 类中文清单 | 可能适合 | 收录标准较松，但引流效果弱 |
| `awesome-selfhosted` | **不适合** | 只收需要服务端部署的项目，桌面工具不收 |

> 建议：先把 winget + 酷安 + AlternativeTo 跑通，再考虑 awesome 列表。不要一开始铺太散。

---

## 七、每次发版要同步改什么（重要）

这些清单里**写死了版本号和哈希**，发新版不改就会 404 或校验失败：

| 文件 | 要改的字段 |
|---|---|
| `winget/*.yaml`（3 处） | `PackageVersion`、`InstallerUrl`、`InstallerSha256`、`ReleaseNotesUrl` |
| `scoop/pdf-privacy-masker.json` | `version`、`architecture.64bit.url`、`hash`（`checkver` 会自动提示） |

哈希可以用 `certutil -hashfile <文件> SHA256` 算，或直接从 GitHub Release 的 assets API 里读 `digest` 字段。

---

## 八、还没做、需要你拍板的两件事

1. **官网加「安装方式」区块**：写上 `winget install ...` 和 `scoop install ...` 两行命令。
   这会改动官网首页，我没有擅自动。要改的话说一声。

2. **发版时自动生成 winget 清单并提 PR**：可以做成 GitHub Actions，以后发版自动更新。
   工作量中等（约 100 行 YAML + 脚本），收益是「以后不用手动改版本号」。
