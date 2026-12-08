# 发布 Release 操作指南（网页点击版，不用命令行）

> 这份文件只解决一件事：**把新版本放到 GitHub 的 Releases 页面上，并保证两端「检查更新」能读到。**
> 文中所有 `v<版本号>` 都替换成本次要发的版本（例：`v1.4.6.1`，四段写法）。早期有一个附件叫 `PDF.exe`（旧命名，没版本号、也不是 apk），那种文件名读不出任何版本，所以不会干扰判断。
>
> **这一版有个新东西要先知道**：程序启动会自动检查更新，提醒力度（建议 / 强烈建议）由发布正文第一行的标记决定，两档都能关掉（见第二节「第 4 步 前半」与第八节）。

你已经备好的东西在 `release/<版本号>/`：

| 文件 | 用途 | 大小 |
| --- | --- | --- |
| `PDFPrivacyMasker-<版本号>.exe` | Windows 安装包，**上传** | 约 73 MB |
| `PDFPrivacyMasker-<版本号>-arm64.apk` | 安卓安装包，**上传** | 约 47 MB |
| `RELEASE-NOTES.md` | Release 正文，**复制粘贴** | — |
| `SHA256SUMS.txt` | 校验和，**建议一起上传**，给愿意核对的人用 | — |

`RELEASE-NOTES.md` 不要上传，它是给你复制正文用的。

**发布前先对账（脚本自动做）**：用 `dev/publish_github_release.py` 发版时，脚本会先核对 tag、`pdfmask.py` 的 `VERSION`、`version_info.txt` 的 `FileVersion`、`android/app/build.gradle.kts` 的 `appVersionName` 四处，以及两个安装包的文件名——必须全都指向同一个版本号，否则直接拒绝发布。这条规则专治「发布页上版本号是最新的，里面的东西其实不是」：改了代码却没动版本号、或者拿旧包改个文件名充数，都会在这里被拦下。真需要跳过用 `--force`，但别这么干。

**Linux 包本机出，CI 作兜底**：`linux-appimage` 工作流仍会在 ubuntu-22.04 上构建并挂到同一个 Release，但**默认路径改成本机 WSL**——`python dev/build_appimage_local.py` 会同步源码到 `/root/pdfmask-build`、构建 + 冒烟、回拷产物。WSL 也是 Ubuntu 22.04，glibc 基线同为 2.35，不会出现 `GLIBC_2.xx not found`。**不要用 Windows 本机直接跑 PyInstaller 冒充 Linux 包**，那才是真正会崩的做法。CI 保留作兜底：本地环境坏了、或要验证云端一致时，仍然等它跑完看一眼。

**文案脱敏（硬规则，每次改 Release 正文/CHANGELOG 都要过一遍）**：更新说明、CHANGELOG、README、文档里**不写具体姓名、完整住址、门牌号、证件号码**，也不写「真实文档 / 虚拟文档」这类会暗示来源的措辞。要举例子就用中性替代——「某份表单」「某个姓名」「××省××市××区××路」。缺陷描述只讲**机制**（框量到哪、块多大、缝在哪），不靠复述原文内容来证明。写完自己 grep 一遍当事人姓名与地址关键词，命中数为 0 才算完。

**只改正文不必重发包**：已经发出去的 Release 如果只是文案要改，跑 `python dev/update_release_notes.py v<版本号>`，它会用 `release/<版本号>/RELEASE-NOTES.md` 同时 PATCH GitHub 与 Gitee 的正文，附件、tag 都不动，发布时间沿用线上原有前缀。重跑 `publish_all.py` 会把几百 MB 的包再传一遍，没必要。

**上传前至少核对这四项**：exe 的文件属性版本与产品版本都等于本次版本号；两个包的 SHA256 与 `SHA256SUMS.txt` 逐字一致；拿真实文件名试跑版本解析，两个包都能正确读出本次版本号；apk 的签名 SHA1 与上一版一致（不一致就不能覆盖安装）。

---

## 一、先记住顺序：源码在前，Release 在后

Release 的 tag 会指向仓库当时的代码。如果先发 Release、后传源码，`v<版本号>` 这个 tag 指向的还是旧代码，AGPL 要求的“提供能构建出该安装包的完整源码”就不成立。

**所以顺序永远是：先推代码，再发 Release。** 推完确认仓库里的版本号已经变成本次要发的那个，再去建 Release。

判断源码是否到位：打开根目录的 `pdfmask.py`，搜 `VERSION = "`；再打开 `android/app/build.gradle.kts`，搜 `appVersionName = "`（四段写法），两处版本号都与本次发版一致。`versionCode` 不用核对——它由 `appVersionName` 自动算出来。

---

## 二、建 Release（6 步）

全部在浏览器里点。

### 第 1 步 打开新建页

两种入口，效果一样：

- 直接打开：`https://github.com/neurotracee/pdf-privacy-masker/releases/new`
- 或从仓库首页右侧点「Releases」→ 右上角「Draft a new release」

### 第 2 步 填 tag

看到「Choose a tag」按钮，点它，在输入框里敲：

```
v<版本号>
```

下方会出现一条 **「Create new tag: v<版本号> on publish」**，点它选中。
右边「Target」保持 `main` 不动。

> 为什么强调 `v`：程序优先从附件文件名读版本，读不到才退回 tag。tag 不带 `v` 也能认，但仓库里已有的 tag 都带，统一更省事。

### 第 3 步 填标题

「Release title」里填：

```
v<版本号> 这一版最要紧的那件事 · 本次更新：安卓端
```

最后那半句按实际填：**双端** / **仅 Windows** / **仅安卓**。只发一端时，另一端的
检查更新不会动（各端只比自己安装包名里的版本号），所以正文和标题都要写清只影响哪一端，
否则用户会去下载页找一个不存在的包。

### 第 4 步 粘贴正文（第一行决定「建议更新」还是「强烈建议更新」）

用记事本或任意编辑器打开 `release/<版本号>/RELEASE-NOTES.md`，**全选复制**，粘到「Describe this release」大框里。
表格、列表、锚点链接都能正常显示，不用改。

> 正文是**中英双语**：中文在前，第二行是 `**中文** ｜ [English ↓](#english)`。
> 英文版在 `## English` 标题下面，`English ↓` 是页内锚点，点了会直接跳到英文段；英文段顶部的 `[中文 ↑](#中文版)` 跳回中文。
> **一整份一起粘**，不要只粘中文——少了下半段，`English ↓` 就成了死链。

**正文最顶部必须有发布时间标注**，写成 `**发布时间：2026/11/30** ｜ …`（跟语言切换同一行）。
用**这一版实际发布的那一天**，不是改正文那天、也不是今天；以后不管谁在什么时候改这页文字，
日期都不动，免得有人点「最新版」却看到一个被改过的旧版本、分不清哪个新哪个旧。精度按这个来：

| 当天情况 | 写到 | 例子 |
| --- | --- | --- |
| 只发这一版 | 日 | `2026/11/30` |
| 当天发了第二、第三版 | 时 | `2026/11/18 19时` |
| 同一个小时连发两版 | 分 | `2026/11/18 19:58` |
| 很早的历史版、查不到准确时间 | 尽量到日 | `2026/11/1` |

一律北京时间。用脚本发版时 `publish_github_release.py` 会自动算好并加上，不用手写；
网页手工发版就照上表自己填。改旧版正文时保留原来的日期，别刷成今天。

**正文第一行是给程序读的标记：**

```
更新级别：建议
```

- 保持「建议」→ 蓝色提醒，用户点「暂不更新」先被劝一句，再点一次就放行；
- 改成 `更新级别：强烈建议` → 橙红提醒、话更重，挽留也更强，但**照样能关**；
- 整行删掉 → 按「建议」处理。

两档都不拦路：窗口右上角一直有 ×，挽留只有一次，第二次点就一定关得掉。

这一行**必须自己单独占一行、顶格写**。写在表格里、句子中间、或者用代码块包起来都不算——这是故意的，免得正文里举例说明时把所有人误判。

> RELEASE-NOTES 底部有一小段「不要粘」的提示，那一段自己会写明怎么改，粘的时候别把它一起框进去（多粘了也不影响，只是难看）。

**「安装前须知」不再写进正文，只留一句话 + 一个链接。** 2026 年 12 月 8 日起用户明确要求：那段说明不随版本变化，每次正文里重抄一遍只会把更新内容挤到看不见的地方。

正文里固定写这一句（放在「一句话」之后、「更新内容」之前）：

```
> 装之前请看 [安装前须知](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md)：为什么安卓会提示「开发者身份未验证」、为什么提示「信息将被第三方收集」、Windows 为什么会提示「已保护你的电脑」，以及本程序唯一的联网行为。
```

英文正文对应：

```
> Before installing, read [Before You Install](https://github.com/neurotracee/pdf-privacy-masker/blob/main/docs/before-install.md): why Android says "unverified developer", why it warns about third-party data collection, why Windows shows "Windows protected your PC", and the only network access this app performs.
```

- 正文内容维护在 `docs/before-install.md`（中英双语，一份文件），改一次全版本通用。
- GitHub 上的这个链接走 `blob/main`，**不需要**每次发版改版本号。
- 应用内的更新弹窗仍保留精简版安装提示（`ui/UpdateNotes.kt` 的 `InstallHint()`）——那是用户点「下载」前唯一一定会看到的地方，不能只靠链接。

### 第 5 步 传附件（最容易出错的一步）

找到「Attach binaries by dropping them here or selecting them」那块区域：

1. 打开打包目录下本次的 `release/<版本号>/` 文件夹
2. 选中 `PDFPrivacyMasker-<版本号>.exe` 和 `PDFPrivacyMasker-<版本号>-arm64.apk` 两个文件
3. 直接拖进那块区域（或点「selecting them」选这两个文件）
4. 等进度条走完，两个文件名出现在下方列表里

传完必须**逐字核对文件名**，这三个特征一个都不能少：

| 必须有 | 为什么 |
| --- | --- |
| 前缀 `PDFPrivacyMasker-` | 程序靠这个前缀 + 后缀来认定"这是本平台的包" |
| 中间 `<版本号>` | **版本号就是从这里读的**，没有它就会退回读 tag |
| exe 结尾 `.exe`、apk 结尾 `-arm64.apk` | Windows 只认 `.exe`，安卓只认 `.apk` |

**不要**用中文名（`PDF隐私打码工具.exe`）、不要带空格、不要写成 `PDFPrivacyMasker-1.4.exe` 这种缺位的版本号（会被读错）。

`SHA256SUMS.txt` 想传就一起传，不传不影响任何功能。

### 第 6 步 检查两个勾选框，然后发布

页面底部有两个勾：

- **「Set as a pre-release」** —— **不要勾**
- **「Set as the latest release」** —— 保持默认（勾着就对）
- 「Save as draft」不要点

然后点绿色 **「Publish release」**。

> 为什么不能勾 pre-release：程序的检查更新会跳过草稿、但**不跳过**预发布；可「打开下载页」用的是 `/releases/latest`，GitHub 不把 pre-release 算作 latest，会把用户送到 v1.3.0 去。结果就是"提示有新版本，点开却下到旧版"。所以别勾。

---

## 三、发完当场自检（3 分钟）

### 检查 1：看接口里有没有本次的两个包

浏览器打开：

```
https://api.github.com/repos/neurotracee/pdf-privacy-masker/releases
```

在最上面那一坨里找 `"tag_name": "v<版本号>"`，然后往下找 `"name":`，应该出现：

```
"name": "PDFPrivacyMasker-<版本号>.exe"
"name": "PDFPrivacyMasker-<版本号>-arm64.apk"
```

两个都在，且 `"draft": false`、`"prerelease": false`，就对了。

### 检查 2：下载页要落在本次版本

打开 `https://github.com/neurotracee/pdf-privacy-masker/releases/latest`，地址栏应该自动变成 `.../releases/tag/v<版本号>`。
如果还停在 `v1.3.0`，说明第 6 步勾了 pre-release，回去编辑取消。

### 检查 3：两端真点一次「检查更新」

- Windows：打开新 exe → 右上角「设置」→「版本与更新」→「检查更新」。当前版本应等于本次发版版本，应该显示"已是最新版本"。
- 安卓：装本次版本 → 设置 →「版本与更新」→「检查更新」，同样显示已是最新。

这一步的真正意义是**反向验证命名对不对**：如果 Windows 报"仓库里还没有适用于本平台的安装包"，就是 exe 名字里没有被认出的版本；如果显示"发现新版本 1.3.0"，就是附件名解析乱了。

---

## 四、发布后想改什么，怎么改

| 想改 | 怎么做 |
| --- | --- |
| 正文写错了 | Releases 页面右上「编辑」铅笔图标 → 改正文 → 「Update release」。不用重新传包 |
| 附件传错了 / 想换 | 编辑页面附件右上角有删除（垃圾桶）图标，删掉再拖新的进去。**删了旧附件，旧直链会 404**，但检查更新走接口、不受影响 |
| 忘了传 apk | 编辑页面同一处继续上传即可，不用重新发版 |
| tag 写成了 `v1.4` | 只能删掉整个 Release 重建（tag 会跟着删）。所以第 2 步慢一点 |
| 想撤回整版 | 编辑页面底部「Delete this release」。tag 会留着，需要另外去 Tags 里删 |

---

## 五、老 v1.3.0 那个 `PDF.exe` 要不要改名

**结论：不用改，也别改。**

理由：

1. 程序读版本时按"文件名里有没有版本号"过滤，`PDF.exe` 里读不出 `x.y.z.w`，会被直接跳过，不会盖住新版本。
2. 那个文件名是当初分享出去的，可能已经有人在用直链下载；改名会让旧链接 404。
3. 它在页面上留着反而是历史记录，v1.3.0 的正文里也写着这个文件名。

以后每一版都按 `PDFPrivacyMasker-<版本>.exe` / `PDFPrivacyMasker-<版本>-arm64.apk` 命名就不会再出现这个问题。规则已写进 `docs/05-构建与发布.md` 第 5.1 节。

---

## 六、发版时到底要传哪些文件

代码现在是用 git 推的，`git push` 一次就把所有改动带上去了，**不需要在网上一个个点**。

如果哪次必须在网页上手动传（换了电脑、手边没有 git），判断方法很简单：以本地仓库为准，把 `git status` 里有改动的文件全传一遍。手写清单一定会漏——本节早期版本就列过一份「本次要传的文件」，两版之后就完全对不上了，所以删掉了。

只有一类文件在网页上要格外注意：`.github/workflows/` 里的工作流。GitHub 要求令牌带 `workflow` 权限才能推，没有这个权限时只能网页新建。

**千万别传**：`release/`、`dist/`、`build/`、`android/app/build/`、`android/keystore.properties`、`*.jks`、`local.properties`、`dev/_ui/`。要么是产物、要么是密钥，`.gitignore` 已经拦了，但手动拖拽能绕过去，上传时看清文件名。

---

## 七、哪些东西不能进仓库

`.gitignore` 已经挡住了打包产物和密钥。手动拖拽上传不受它约束，所以列一下，上传时留个心：

| 路径 | 为什么不传 |
| --- | --- |
| `release/`、`dist/` | 安装包与打包中间产物，体积大；发布走 Release 附件 |
| `build/`、`android/app/build/`、`__pycache__/` | 编译缓存，能重新生成 |
| `android/keystore.properties`、`*.jks` | **签名密钥，泄露等于别人能冒充你发安装包** |
| `local.properties` | 本机 SDK 路径，换台机器就不对了 |

`test/` 是例外，它**应该**在仓库里——`dev/selfcheck.py` 要用这几个 PDF 跑端到端检查。里面都是自己造的样例，不含任何具体个人信息。

---

## 八、以后每次发版，只要三步

1. 改三处版本号：`pdfmask.py` 的 `VERSION`、`version_info.txt` 两处、`android/app/build.gradle.kts` 的 `appVersionName`（安卓的 `versionCode` 会自动算出来，不用手填）。版本号写四段，例 `1.4.6.1`。
2. 打包，把产物按 `PDFPrivacyMasker-<新版本>.exe`、`PDFPrivacyMasker-<新版本>-arm64.apk` 命名，放到 `release/<新版本>/`。
3. 回到本文第二节，把文中的 `v<版本号>` 全部替换成新版本号，正文换成 `CHANGELOG.md` 新增的那一节——**别忘了第一行那句「更新级别：建议」**，删掉它等于按建议处理；想让提醒更重就写成 `更新级别：强烈建议`，但两档都关得掉。

> 小抄：想让某一版提醒更重，就把正文第一行改成 `更新级别：强烈建议`，别的话照常写。发完拿旧版打开一次：徽标是橙红色、标题是「强烈建议更新到 vX」，点「暂不更新」会多问一句——就是读到了；如果还是普通蓝标，说明那一行没顶格或被包进了代码块。

`CHANGELOG.md` 只往后加新节，**不要改旧节**——旧节对应的是别人已经下载过的版本，改了就对不上了。

---

## 九、Gitee 那边的配额与版本顺序（网页操作同样适用）

GitHub 的 Release 附件没有这个烦恼，**Gitee 有**：整个仓库所有历史版本的附件加起来只有 **1 GB**。所以 Gitee 这边统一按下面几条办，完整规则见 [05-构建与发布.md 5.4 节](05-构建与发布.md#54-gitee-附件配额与版本顺序规范必须照做)。

1. **最新版和上一版的三端包都留在 Gitee**。发新版时，Gitee 上最新版要有 Windows exe + 安卓 apk + Linux AppImage + SHA256SUMS；上一版同样保留三端包。**不要写「Windows 只发 GitHub」或「Linux 只发 GitHub」**——**只要配额没满（已用 + 本包 ≤ 1 GB）就三端都留**，脚本会自己判断并在跳过时说明原因，不要预先替用户砍平台。**搬运已全自动**：GitHub 一侧（代码、tag、Release 正文、exe/apk、CI 产出的 AppImage）由 AI 负责；Gitee 一侧由 `publish_all.py` 一次传完——它会先用 `dev/fetch_appimage_accel.py` 从 `github.akams.cn` 的公益节点自动测速、多节点分段下载 AppImage 并校验 SHA256，再带 `--with-appimage` 把三端一起推上去。**不要把下载/上传甩给用户**；只有自动取回失败时才回退到人工（用户手动传，或把文件交给 AI 代传）。更早版本的附件**由发版脚本自动清理**：正常跑一次 `python dev/sync_gitee_releases.py`，新版附件传完后它会自动删掉第 3 个及更早版本的安装包、正文保留并补一段「去 GitHub 下载」说明。单独补清可用 `--prune-old-assets`（先加 `--dry-run` 看清单），要临时多留几版用 `--keep-recent N`。
2. **别交错操作**。绝对不要「从旧版本开始删附件 → 再给新版本加附件 → 回头改旧版本文字」。Gitee 的「最新版」是**最后创建的那个非预发布 Release**，不是版本号最大的那个；中间夹一次历史版本补建，页面上的最新版就会变成旧版本。2026-11-15 已经因此把 latest 顶成过 v1.4.1。
3. **固定顺序**：先推代码 → GitHub 建 Release 传全部附件 → Gitee 建最新版 Release（必须最后创建）→ 传附件 → 跑 `python dev/sync_gitee_releases.py`（自动清旧版附件 + 自动校验） → 打开 `https://gitee.com/bio234/pdf-privacy-masker/releases/latest` 确认落在本次 tag。
4. **配额不够时**：先用 `--prune-old-assets` 批量清掉**更早版本**的附件腾地方，保证保留的两个版本两端包齐全；不要为了腾地方临时删某个旧版本，更不要把 Windows 最新版推给 GitHub。GitHub 那一侧始终有全部版本。
5. **历史版本给用户指路**：旧版页面只留更新说明，顶部统一贴这段（`<版本号>` 换成该版 tag）：

   > **本页是历史版本，安装包已从 Gitee 移除。** Gitee 仓库的 Release 附件总额度只有 1 GB，只保留**最新版与上一版**两个版本的安装包（Windows exe 和安卓 apk 都留在本站）；更早版本的附件已统一清理，只能麻烦你到 GitHub 发布页查看和下载。
   > 这一版的发布页（Windows / 安卓安装包都在 Assets 区）：
   > https://github.com/neurotracee/pdf-privacy-masker/releases/tag/`<版本号>`
   > 全部历史版本：https://github.com/neurotracee/pdf-privacy-masker/releases
   > 只想装软件用的话，直接下最新版：https://gitee.com/bio234/pdf-privacy-masker/releases/latest

6. **补建历史版本一律勾 pre-release**，补完立刻跑校验。校验不通过前，别在任何地方写「Gitee 最新版可下载」。
