# 自然流量层：上架与收录操作指引

> 目标：让人**主动搜软件**的时候能找到它，而不是靠你天天发内容。
> 本目录里的清单已经生成并校验通过，剩下的动作按「谁能做」分成三类。

---

## 状态总览

| 平台 | 作用 | 我做到哪一步 | 还需你做什么 |
|---|---|---|---|
| **winget**（Windows） | 用户敲 `winget install` 就能装 | 清单已更新到 1.4.12.1；**已纳入每版同步**，旧 PR #495843 仍 open、卡在人工审核 | 到 PR 页面催审，或按 1.4.12.1 重提（见第一节） |
| **Scoop**（Windows） | 技术用户装命令行工具的地方 | **bucket 仓库已建好并上线** `neurotracee/scoop-bucket` | 无，用户现在就能装 |
| **F-Droid**（Android） | 只收开源应用的商店 | RFP 正文已写好，并已写明 ONNX 预编译问题 | 用 GitLab 账号发一个 issue |
| **酷安**（Android） | 国内安卓用户找工具的主力 | 上架文案、截图清单已写好 | 实名账号提交，等审核 |
| **AlternativeTo**（海外） | 别人搜「XX 替代品」时找到你 | 英文条目、要勾选的替代品清单已写好 | 登录提交 |
| **awesome 列表** | GitHub 分类清单，顺带引流 | 候选列表见文末 | 逐个判断是否合适再提 PR |

> 我做不了的部分都卡在「需要第三方账号实名登录」这一步，不是技术问题。

---

## 一、winget —— 清单就绪，PR 卡在人工审核

清单位置：`dev/distribution/winget/`，**已更新到当前版本 1.4.12.1**（旧 PR 里是 1.4.10.3）。
**从 1.4.12.1 起，WinGet 是第 5 个交付渠道，每版由 `dev/stamp_assets.py` 同步版本/URL/SHA256，**
`dev/check_five_channels.py` 发版前逐项核对；不再需要人记得单独改。
本地校验：`winget validate --manifest dev/distribution/winget` → 清单验证成功；安装包与隐私政策 URL 均返回 200，SHA256 与官方 Release 资产一致。
隐私政策已指向专门的 `https://neurotracee.github.io/pdf-privacy-masker/privacy.html`。

**PR 现状（2026-12-11 核查）**：<https://github.com/microsoft/winget-pkgs/pull/495843>
仍是 open、未合并；CLA 已签；机器人最后一轮报「需要仓库管理员人工审核」，之后一直无人处理（微软志愿者审核，排队慢是常态）。

### 你需要做的

到 PR 页面留言催审即可（一句 `Friendly ping, this PR has been pending review for a while. Thanks!` 就行）。审核是微软志愿者做的，无法代劳。

### 如果 PR 最终被关闭或过期

清单已备好，按任一方式用**当前版本**重提：

- **方式 A**：下载 wingetcreate 后执行
  `wingetcreate submit --token <GitHub Token> <清单目录>`
- **方式 B**：在 GitHub 网页上按 `manifests/n/Neurotracee/PDFPrivacyMasker/1.4.12.1/` 路径手工建文件并提 PR

> 注：`winget-pkgs` 的默认分支是 `master`，不是 `main`；新 PR 请带 1.4.12.1，别再用旧号。

---

## 二、Scoop —— 已完成，可直接使用

仓库已建好并上线：<https://github.com/neurotracee/scoop-bucket>
里面已放好 `bucket/pdf-privacy-masker.json` 和 README。

用户这样装：

```
scoop bucket add neurotracee https://github.com/neurotracee/scoop-bucket
scoop install pdf-privacy-masker
```

以后每次发版，只需要改仓库里 `bucket/pdf-privacy-masker.json` 的 **`version`、`url`、`hash`** 三个字段
（`checkver` 会自动检测到新版并提示）。

> 没有提 PR 到官方 Extras，是因为 Extras 要求"官方安装包"规范，我们是便携式单文件 exe，自建 bucket 更稳、也完全自主。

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
